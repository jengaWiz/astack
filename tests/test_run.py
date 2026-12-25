from __future__ import annotations

import json
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from astack.cli import EXIT_ERROR, EXIT_OK, main
from astack.config import CONFIG_FILE, Config, load_config
from astack.run import run

SPEC = "# Add\n\nAcceptance criteria:\n- add(2, 3) returns 5\n"

FAILING_TEST = "from calc import add\n\ndef test_add():\n    assert add(2, 3) == 5\n"

IMPLEMENTATION = "def add(a, b):\n    return a + b\n"

REVIEW_OUTPUT = "## Correctness\nLooks good.\n"


def git(root: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


def _writer(path: str, content: str) -> str:
    return f"""
        from pathlib import Path
        Path({path!r}).parent.mkdir(parents=True, exist_ok=True)
        Path({path!r}).write_text({content!r})
    """


def _make_agent_script(tmp_path: Path, name: str, body: str) -> str:
    """Write a Python script and return its path as string."""
    script = tmp_path / f"{name}.py"
    script.write_text(textwrap.dedent(body))
    return str(script)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Set up a repo with a spec and clean tree. No locked tests yet (write-tests creates them)."""
    root = tmp_path / "repo"
    (root / "tests").mkdir(parents=True)
    (root / "calc.py").write_text("")
    (root / "spec.md").write_text(SPEC)
    git(root, "init", "-q")
    subprocess.run(
        ["git", "config", "user.name", "test"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.email", "test@test"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "init")
    # Tag main so git diff main...HEAD works
    git(root, "tag", "main")
    return root


def _setup_agents(repo: Path, tmp_path: Path) -> None:
    """Install fake test-writer, builder, and reviewer agents."""
    tw_script = _make_agent_script(
        tmp_path, "test_writer", _writer("tests/test_add.py", FAILING_TEST)
    )
    builder_script = _make_agent_script(tmp_path, "builder", _writer("calc.py", IMPLEMENTATION))
    reviewer_script = _make_agent_script(
        tmp_path,
        "reviewer",
        f"""
        import sys
        sys.stdout.write({REVIEW_OUTPUT!r})
        """,
    )
    tw_cmd = json.dumps([sys.executable, tw_script, "{prompt}"])
    builder_cmd = json.dumps([sys.executable, builder_script, "{prompt}"])
    reviewer_cmd = json.dumps([sys.executable, reviewer_script, "{prompt}"])
    config = (
        f"[agents.tw]\ncommand = {tw_cmd}\n"
        f"[agents.builder]\ncommand = {builder_cmd}\n"
        f"[agents.reviewer]\ncommand = {reviewer_cmd}\n"
        '[roles]\ntest_writer = "tw"\nbuilder = "builder"\nreviewer = "reviewer"\n'
    )
    (repo / CONFIG_FILE).write_text(config)
    git(repo, "add", CONFIG_FILE)
    git(repo, "commit", "-q", "-m", "config")


def _load_config(repo: Path) -> Config:
    return load_config(repo)


def test_full_pipeline(repo: Path, tmp_path: Path) -> None:
    _setup_agents(repo, tmp_path)
    result = run(repo / "spec.md", repo, _load_config(repo), base="main", timeout=60)
    assert result.write_tests.new_tests == ["tests/test_add.py"]
    assert result.build.tests_passed > 0
    assert result.review.findings.strip()
    assert result.review.output_path.exists()


def test_pipeline_commits_between_stages(repo: Path, tmp_path: Path) -> None:
    _setup_agents(repo, tmp_path)
    run(repo / "spec.md", repo, _load_config(repo), base="main", timeout=60)
    # Should have at least 2 commits after init+config: test commit + build commit
    log = subprocess.run(
        ["git", "log", "--oneline"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    )
    lines = [line for line in log.stdout.strip().splitlines() if line.strip()]
    # init + config + test commit + build commit = at least 4
    assert len(lines) >= 4


def test_pipeline_stops_on_write_tests_failure(repo: Path, tmp_path: Path) -> None:
    """If write-tests fails, build and review should not run."""
    # Agent that writes no tests
    tw_script = _make_agent_script(tmp_path, "test_writer", "pass\n")
    builder_script = _make_agent_script(tmp_path, "builder", _writer("calc.py", IMPLEMENTATION))
    reviewer_script = _make_agent_script(
        tmp_path, "reviewer", "import sys\nsys.stdout.write('ok')\n"
    )
    tw_cmd = json.dumps([sys.executable, tw_script, "{prompt}"])
    builder_cmd = json.dumps([sys.executable, builder_script, "{prompt}"])
    reviewer_cmd = json.dumps([sys.executable, reviewer_script, "{prompt}"])
    config = (
        f"[agents.tw]\ncommand = {tw_cmd}\n"
        f"[agents.builder]\ncommand = {builder_cmd}\n"
        f"[agents.reviewer]\ncommand = {reviewer_cmd}\n"
        '[roles]\ntest_writer = "tw"\nbuilder = "builder"\nreviewer = "reviewer"\n'
    )
    (repo / CONFIG_FILE).write_text(config)
    git(repo, "add", CONFIG_FILE)
    git(repo, "commit", "-q", "-m", "config")
    with pytest.raises(Exception, match="did not add any test files"):
        run(repo / "spec.md", repo, _load_config(repo), base="main", timeout=60)


def test_cli_run(repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _setup_agents(repo, tmp_path)
    code = main(
        [
            "--root",
            str(repo),
            "run",
            str(repo / "spec.md"),
            "--base",
            "main",
            "--timeout",
            "60",
        ]
    )
    assert code == EXIT_OK
    out = capsys.readouterr().out
    assert "Pipeline complete" in out


def test_cli_run_reports_errors(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # No agents configured, dirty tree will cause error
    (repo / "scratch.txt").write_text("uncommitted")
    code = main(
        [
            "--root",
            str(repo),
            "run",
            str(repo / "spec.md"),
            "--timeout",
            "60",
        ]
    )
    assert code == EXIT_ERROR
    assert "astack:" in capsys.readouterr().err
