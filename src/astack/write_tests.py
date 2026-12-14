"""Stage 2: the test-writer agent writes failing tests from a spec, then they are locked.

Guarantees enforced here, outside the agent:
- the working tree is clean before the agent starts;
- the agent may only add new test files under the tests directory;
- the new tests must fail before any implementation exists (red);
- the new tests are added to the protected-test lock.
"""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from astack import lockfile
from astack.agents import DEFAULT_TIMEOUT_SECONDS, run_agent
from astack.config import Config
from astack.errors import AstackError

PYTEST_TESTS_FAILED = 1
PYTEST_COLLECTION_ERROR = 2  # e.g. the module under test does not exist yet

PROMPT_TEMPLATE = """\
You are the test writer in a quality-gated development pipeline.
Read the specification below and write pytest tests for its acceptance criteria.

Rules:
- Only add new files inside `{tests_dir}/`, named `test_*.py` (or a `conftest.py`).
- Do not create, edit or delete any other file. Do not write implementation code.
- Test the behaviour the spec describes, not implementation details.
- The feature is not implemented yet, so the tests must fail right now.
- Cover every acceptance criterion, including the edge cases and errors it states.

Specification ({spec_name}):
---
{spec}
---
"""


class StageError(AstackError):
    """Raised when a pipeline stage's guarantees are not met."""


@dataclass(frozen=True)
class WriteTestsResult:
    agent: str
    new_tests: list[str]
    lock: Path


def _run(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=False
    )


def working_tree_changes(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = set()
    entries = proc.stdout.split("\0")
    i = 0
    while i < len(entries):
        entry = entries[i]
        i += 1
        if not entry:
            continue
        status, path = entry[:2], entry[3:]
        if status == "??":
            untracked.add(path)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def _is_allowed_test_file(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def build_prompt(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def write_tests(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError("working tree must be clean before the test writer runs")

    prompt = build_prompt(spec_path, tests_dir)
    name, command = config.command_for("test_writer")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise StageError(f"test writer '{name}' exited {result.returncode}: {detail}")

    untracked, changed = working_tree_changes(root)
    if changed:
        raise StageError(
            "test writer modified or deleted existing files: " + ", ".join(sorted(changed))
        )
    outside = sorted(p for p in untracked if not _is_allowed_test_file(p, tests_dir))
    if outside:
        raise StageError("test writer created files outside the rules: " + ", ".join(outside))
    new_tests = sorted(untracked)
    if not new_tests:
        raise StageError(f"test writer '{name}' did not add any test files")

    red = _run([sys.executable, "-m", "pytest", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)
