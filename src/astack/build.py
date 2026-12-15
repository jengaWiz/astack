"""Stage 3: the builder agent implements the feature so all locked tests pass.

Guarantees enforced here, outside the agent:
- the working tree is clean before the agent starts;
- locked tests are intact before and after the agent runs (astack verify);
- all locked tests pass after the agent finishes.
"""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from astack import lockfile
from astack.agents import DEFAULT_TIMEOUT_SECONDS, run_agent
from astack.config import Config
from astack.errors import AstackError
from astack.write_tests import working_tree_changes

PROMPT_TEMPLATE = """\
You are the builder in a quality-gated development pipeline.
Read the specification and the locked test files below, then implement the feature
so that every test passes.

Rules:
- Do NOT edit, delete, or rename any test file listed below.
- Implement the minimum code needed to make all tests pass.
- You may create new source files or edit existing ones (outside the test directory).
- Do not add any test files.

Specification ({spec_name}):
---
{spec}
---

Locked test files ({n_tests} file(s)):
{test_listing}
"""


class BuildError(AstackError):
    """Raised when the build stage's guarantees are not met."""


@dataclass(frozen=True)
class BuildResult:
    agent: str
    files_changed: list[str]
    tests_passed: int
    tests_total: int


def _run(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=False
    )


def _test_listing(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def build_prompt(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def _parse_pytest_summary(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def build(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )
