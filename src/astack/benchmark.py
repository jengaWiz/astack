"""Benchmark: compare plain-agent vs astack pipeline on coding tasks.

Each task has a spec (what the agent sees) and hidden tests (what it doesn't).
The runner clones a target repo, runs both approaches, then scores each on:
hidden-test pass rate, mutation score, Semgrep findings, time, and tokens.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import cast

from astack.agents import run_agent
from astack.config import Config, load_config
from astack.errors import AstackError


class BenchmarkError(AstackError):
    """Raised when a benchmark task fails to set up or score."""


TASK_DIR = "benchmarks/tasks"


@dataclass(frozen=True)
class Task:
    name: str
    spec: str
    hidden_tests: Path
    task_dir: Path


@dataclass
class TaskScore:
    task: str
    approach: str
    hidden_tests_total: int = 0
    hidden_tests_passed: int = 0
    mutation_score: float = 0.0
    semgrep_findings: int = 0
    duration_seconds: float = 0.0
    agent_exit_code: int = -1

    @property
    def hidden_test_rate(self) -> float:
        if self.hidden_tests_total == 0:
            return 0.0
        return self.hidden_tests_passed / self.hidden_tests_total


@dataclass
class BenchmarkResult:
    repo_url: str
    repo_ref: str
    tasks: list[str]
    scores: list[TaskScore] = field(default_factory=lambda: [])

    def to_dict(self) -> dict[str, object]:
        return {
            "repo_url": self.repo_url,
            "repo_ref": self.repo_ref,
            "tasks": self.tasks,
            "scores": [asdict(s) for s in self.scores],
        }


def discover_tasks(root: Path) -> list[Task]:
    """Find all benchmark tasks under root/benchmarks/tasks/."""
    tasks_dir = root / TASK_DIR
    if not tasks_dir.is_dir():
        raise BenchmarkError(f"no tasks directory at {tasks_dir}")
    tasks: list[Task] = []
    for entry in sorted(tasks_dir.iterdir()):
        if not entry.is_dir():
            continue
        spec_path = entry / "spec.md"
        hidden_path = entry / "hidden_tests.py"
        if not spec_path.exists() or not hidden_path.exists():
            continue
        tasks.append(
            Task(
                name=entry.name,
                spec=spec_path.read_text(encoding="utf-8"),
                hidden_tests=hidden_path,
                task_dir=entry,
            )
        )
    return tasks


def _clone_repo(repo_url: str, ref: str, dest: Path) -> None:
    subprocess.run(  # noqa: S603  # nosemgrep
        ["git", "clone", "--branch", ref, "--depth", "1", repo_url, str(dest)],  # noqa: S607
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )


def _install_target(workdir: Path) -> None:
    subprocess.run(  # noqa: S603  # nosemgrep
        ["pip", "install", "-e", ".[dev]"],  # noqa: S607
        cwd=workdir,
        capture_output=True,
        text=True,
        check=True,
        timeout=300,
    )


def _run_hidden_tests(workdir: Path, hidden_tests: Path) -> tuple[int, int]:
    """Copy hidden tests into the workdir and run them. Returns (total, passed)."""
    dest = workdir / "tests" / "hidden_test_benchmark.py"
    shutil.copy2(hidden_tests, dest)
    proc = subprocess.run(  # noqa: S603  # nosemgrep
        [  # noqa: S607
            "python",
            "-m",
            "pytest",
            str(dest),
            "-v",
            "--tb=short",
            "--no-header",
        ],
        cwd=workdir,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    total, passed = _parse_pytest_results(proc.stdout)
    return total, passed


def _parse_pytest_results(output: str) -> tuple[int, int]:
    """Extract (total, passed) from pytest verbose output."""
    passed = 0
    failed = 0
    for line in output.splitlines():
        if " PASSED" in line:
            passed += 1
        elif " FAILED" in line:
            failed += 1
        elif " ERROR" in line:
            failed += 1
    total = passed + failed
    return total, passed


def _run_semgrep(workdir: Path) -> int:
    """Run Semgrep and return finding count. Returns 0 if semgrep not installed."""
    if shutil.which("semgrep") is None:
        return 0
    proc = subprocess.run(  # noqa: S603  # nosemgrep
        [  # noqa: S607
            "semgrep",
            "--config=auto",
            "--json",
            "--quiet",
            str(workdir),
        ],
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )
    if proc.returncode not in (0, 1):
        return 0
    try:
        data: dict[str, object] = json.loads(proc.stdout)
        raw = data.get("results", [])
        if isinstance(raw, list):
            return len(cast("list[object]", raw))
    except (json.JSONDecodeError, KeyError):
        pass
    return 0


def _run_mutation(workdir: Path) -> float:
    """Run mutmut and return mutation score. Returns 0.0 if mutmut not installed."""
    if shutil.which("mutmut") is None:
        return 0.0
    subprocess.run(  # noqa: S603  # nosemgrep
        ["mutmut", "run", "--no-progress"],  # noqa: S607
        cwd=workdir,
        capture_output=True,
        text=True,
        timeout=600,
        check=False,
    )
    result_proc = subprocess.run(  # noqa: S603  # nosemgrep
        ["mutmut", "results"],  # noqa: S607
        cwd=workdir,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    killed = 0
    survived = 0
    for line in result_proc.stdout.splitlines():
        lower = line.lower().strip()
        if lower.startswith("killed"):
            killed = _extract_count(lower)
        elif lower.startswith("survived"):
            survived = _extract_count(lower)
    total = killed + survived
    if total == 0:
        return 0.0
    return (killed / total) * 100.0


def _extract_count(line: str) -> int:
    for token in line.split():
        if token.isdigit():
            return int(token)
    return 0


def run_plain_agent(
    task: Task,
    workdir: Path,
    config: Config,
) -> TaskScore:
    """Run a plain agent on a task: just give it the spec and let it go."""
    start = time.monotonic()
    name, command = config.command_for("builder")
    prompt = (
        f"Implement the following feature in this codebase.\n\n"
        f"## Spec\n\n{task.spec}\n\n"
        f"Write tests for your implementation. Make sure all existing tests still pass."
    )
    result = run_agent(name, command, prompt, workdir)
    duration = time.monotonic() - start

    total, passed = _run_hidden_tests(workdir, task.hidden_tests)
    semgrep = _run_semgrep(workdir)
    mutation = _run_mutation(workdir)

    return TaskScore(
        task=task.name,
        approach="plain",
        hidden_tests_total=total,
        hidden_tests_passed=passed,
        mutation_score=mutation,
        semgrep_findings=semgrep,
        duration_seconds=duration,
        agent_exit_code=result.returncode,
    )


def run_astack_pipeline(
    task: Task,
    workdir: Path,
    config: Config,
) -> TaskScore:
    """Run the astack pipeline: write-tests -> build -> review."""
    start = time.monotonic()

    tw_name, tw_command = config.command_for("test_writer")
    tw_prompt = (
        f"Write comprehensive pytest tests for the following feature spec. "
        f"Put them in a new test file under tests/.\n\n{task.spec}"
    )
    run_agent(tw_name, tw_command, tw_prompt, workdir)

    build_name, build_command = config.command_for("builder")
    build_prompt = (
        f"Implement the following feature. Tests have already been written — "
        f"make them pass. Do not modify any test files.\n\n## Spec\n\n{task.spec}"
    )
    build_result = run_agent(build_name, build_command, build_prompt, workdir)

    rev_name, rev_command = config.command_for("reviewer")
    rev_prompt = (
        f"Review the implementation against this spec. Report any issues found.\n\n"
        f"## Spec\n\n{task.spec}"
    )
    run_agent(rev_name, rev_command, rev_prompt, workdir)

    duration = time.monotonic() - start

    total, passed = _run_hidden_tests(workdir, task.hidden_tests)
    semgrep = _run_semgrep(workdir)
    mutation = _run_mutation(workdir)

    return TaskScore(
        task=task.name,
        approach="astack",
        hidden_tests_total=total,
        hidden_tests_passed=passed,
        mutation_score=mutation,
        semgrep_findings=semgrep,
        duration_seconds=duration,
        agent_exit_code=build_result.returncode,
    )


def benchmark(
    root: Path,
    repo_url: str,
    repo_ref: str = "benchmark-v0",
    tasks: list[Task] | None = None,
) -> BenchmarkResult:
    """Run the full benchmark: both approaches on every task."""
    if tasks is None:
        tasks = discover_tasks(root)
    if not tasks:
        raise BenchmarkError("no benchmark tasks found")

    config = load_config(root)
    result = BenchmarkResult(
        repo_url=repo_url,
        repo_ref=repo_ref,
        tasks=[t.name for t in tasks],
    )

    for task in tasks:
        for approach_fn, label in [
            (run_plain_agent, "plain"),
            (run_astack_pipeline, "astack"),
        ]:
            with tempfile.TemporaryDirectory(prefix=f"bench-{label}-") as tmpdir:
                workdir = Path(tmpdir) / "repo"
                _clone_repo(repo_url, repo_ref, workdir)
                _install_target(workdir)
                score = approach_fn(task, workdir, config)
                result.scores.append(score)

    return result


def render_comparison(result: BenchmarkResult) -> str:
    """Render a markdown comparison table."""
    lines: list[str] = [
        f"# Benchmark: {result.repo_url} @ {result.repo_ref}",
        "",
        "| Task | Approach | Hidden Tests | Mutation % | Semgrep | Time (s) |",
        "|------|----------|-------------|-----------|---------|----------|",
    ]
    for score in result.scores:
        rate = f"{score.hidden_tests_passed}/{score.hidden_tests_total}"
        lines.append(
            f"| {score.task} | {score.approach} | {rate} "
            f"| {score.mutation_score:.1f} | {score.semgrep_findings} "
            f"| {score.duration_seconds:.1f} |"
        )

    plain_scores = [s for s in result.scores if s.approach == "plain"]
    astack_scores = [s for s in result.scores if s.approach == "astack"]

    if plain_scores and astack_scores:
        lines.append("")
        lines.append("## Summary")
        lines.append("")

        plain_rate = sum(s.hidden_test_rate for s in plain_scores) / len(plain_scores)
        astack_rate = sum(s.hidden_test_rate for s in astack_scores) / len(astack_scores)
        lines.append(f"- Plain agent hidden-test pass rate: {plain_rate:.1%}")
        lines.append(f"- astack pipeline hidden-test pass rate: {astack_rate:.1%}")

        plain_mut = sum(s.mutation_score for s in plain_scores) / len(plain_scores)
        astack_mut = sum(s.mutation_score for s in astack_scores) / len(astack_scores)
        lines.append(f"- Plain agent avg mutation score: {plain_mut:.1f}%")
        lines.append(f"- astack pipeline avg mutation score: {astack_mut:.1f}%")

    return "\n".join(lines) + "\n"
