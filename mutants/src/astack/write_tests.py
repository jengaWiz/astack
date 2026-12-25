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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class StageError(AstackError):
    """Raised when a pipeline stage's guarantees are not met."""


@dataclass(frozen=True)
class WriteTestsResult:
    agent: str
    new_tests: list[str]
    lock: Path
mutants_x__run__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__run__mutmut)
def _run(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=False
    )


def x__run__mutmut_orig(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=False
    )


def x__run__mutmut_1(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        None, cwd=root, capture_output=True, text=True, check=False
    )


def x__run__mutmut_2(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=None, capture_output=True, text=True, check=False
    )


def x__run__mutmut_3(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=None, text=True, check=False
    )


def x__run__mutmut_4(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=None, check=False
    )


def x__run__mutmut_5(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=None
    )


def x__run__mutmut_6(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        cwd=root, capture_output=True, text=True, check=False
    )


def x__run__mutmut_7(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, capture_output=True, text=True, check=False
    )


def x__run__mutmut_8(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, text=True, check=False
    )


def x__run__mutmut_9(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, check=False
    )


def x__run__mutmut_10(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, )


def x__run__mutmut_11(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=False, text=True, check=False
    )


def x__run__mutmut_12(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=False, check=False
    )


def x__run__mutmut_13(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    # Fixed argv (git or this interpreter's pytest); no shell involved.
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=True
    )

mutants_x__run__mutmut['_mutmut_orig'] = x__run__mutmut_orig # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_1'] = x__run__mutmut_1 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_2'] = x__run__mutmut_2 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_3'] = x__run__mutmut_3 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_4'] = x__run__mutmut_4 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_5'] = x__run__mutmut_5 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_6'] = x__run__mutmut_6 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_7'] = x__run__mutmut_7 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_8'] = x__run__mutmut_8 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_9'] = x__run__mutmut_9 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_10'] = x__run__mutmut_10 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_11'] = x__run__mutmut_11 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_12'] = x__run__mutmut_12 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_13'] = x__run__mutmut_13 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_working_tree_changes__mutmut)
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


def x_working_tree_changes__mutmut_orig(root: Path) -> tuple[set[str], set[str]]:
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


def x_working_tree_changes__mutmut_1(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = None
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


def x_working_tree_changes__mutmut_2(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(None, root)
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


def x_working_tree_changes__mutmut_3(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], None)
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


def x_working_tree_changes__mutmut_4(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(root)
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


def x_working_tree_changes__mutmut_5(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], )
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


def x_working_tree_changes__mutmut_6(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["XXgitXX", "status", "--porcelain=v1", "-uall", "-z"], root)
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


def x_working_tree_changes__mutmut_7(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["GIT", "status", "--porcelain=v1", "-uall", "-z"], root)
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


def x_working_tree_changes__mutmut_8(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "XXstatusXX", "--porcelain=v1", "-uall", "-z"], root)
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


def x_working_tree_changes__mutmut_9(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "STATUS", "--porcelain=v1", "-uall", "-z"], root)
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


def x_working_tree_changes__mutmut_10(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "XX--porcelain=v1XX", "-uall", "-z"], root)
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


def x_working_tree_changes__mutmut_11(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--PORCELAIN=V1", "-uall", "-z"], root)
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


def x_working_tree_changes__mutmut_12(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "XX-uallXX", "-z"], root)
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


def x_working_tree_changes__mutmut_13(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-UALL", "-z"], root)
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


def x_working_tree_changes__mutmut_14(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "XX-zXX"], root)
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


def x_working_tree_changes__mutmut_15(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-Z"], root)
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


def x_working_tree_changes__mutmut_16(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode == 0:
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


def x_working_tree_changes__mutmut_17(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 1:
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


def x_working_tree_changes__mutmut_18(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(None)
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


def x_working_tree_changes__mutmut_19(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = None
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


def x_working_tree_changes__mutmut_20(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = None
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


def x_working_tree_changes__mutmut_21(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = set()
    entries = None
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


def x_working_tree_changes__mutmut_22(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = set()
    entries = proc.stdout.split(None)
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


def x_working_tree_changes__mutmut_23(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = set()
    entries = proc.stdout.split("XX\0XX")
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


def x_working_tree_changes__mutmut_24(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = set()
    entries = proc.stdout.split("\0")
    i = None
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


def x_working_tree_changes__mutmut_25(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = set()
    entries = proc.stdout.split("\0")
    i = 1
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


def x_working_tree_changes__mutmut_26(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = set()
    entries = proc.stdout.split("\0")
    i = 0
    while i <= len(entries):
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


def x_working_tree_changes__mutmut_27(root: Path) -> tuple[set[str], set[str]]:
    """Return (untracked paths, other changed paths) relative to the repo root."""
    proc = _run(["git", "status", "--porcelain=v1", "-uall", "-z"], root)
    if proc.returncode != 0:
        raise StageError(f"not a git repository or git failed: {proc.stderr.strip()}")
    untracked: set[str] = set()
    changed: set[str] = set()
    entries = proc.stdout.split("\0")
    i = 0
    while i < len(entries):
        entry = None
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


def x_working_tree_changes__mutmut_28(root: Path) -> tuple[set[str], set[str]]:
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
        i = 1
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


def x_working_tree_changes__mutmut_29(root: Path) -> tuple[set[str], set[str]]:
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
        i -= 1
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


def x_working_tree_changes__mutmut_30(root: Path) -> tuple[set[str], set[str]]:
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
        i += 2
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


def x_working_tree_changes__mutmut_31(root: Path) -> tuple[set[str], set[str]]:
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
        if entry:
            continue
        status, path = entry[:2], entry[3:]
        if status == "??":
            untracked.add(path)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_32(root: Path) -> tuple[set[str], set[str]]:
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
            break
        status, path = entry[:2], entry[3:]
        if status == "??":
            untracked.add(path)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_33(root: Path) -> tuple[set[str], set[str]]:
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
        status, path = None
        if status == "??":
            untracked.add(path)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_34(root: Path) -> tuple[set[str], set[str]]:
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
        status, path = entry[:3], entry[3:]
        if status == "??":
            untracked.add(path)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_35(root: Path) -> tuple[set[str], set[str]]:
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
        status, path = entry[:2], entry[4:]
        if status == "??":
            untracked.add(path)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_36(root: Path) -> tuple[set[str], set[str]]:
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
        if status != "??":
            untracked.add(path)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_37(root: Path) -> tuple[set[str], set[str]]:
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
        if status == "XX??XX":
            untracked.add(path)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_38(root: Path) -> tuple[set[str], set[str]]:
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
            untracked.add(None)
        else:
            changed.add(path)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_39(root: Path) -> tuple[set[str], set[str]]:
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
            changed.add(None)
            if status[0] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_40(root: Path) -> tuple[set[str], set[str]]:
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
            if status[1] in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_41(root: Path) -> tuple[set[str], set[str]]:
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
            if status[0] not in "RC":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_42(root: Path) -> tuple[set[str], set[str]]:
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
            if status[0] in "XXRCXX":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_43(root: Path) -> tuple[set[str], set[str]]:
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
            if status[0] in "rc":
                i += 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_44(root: Path) -> tuple[set[str], set[str]]:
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
                i = 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_45(root: Path) -> tuple[set[str], set[str]]:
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
                i -= 1  # skip the rename/copy source path
    return untracked, changed


def x_working_tree_changes__mutmut_46(root: Path) -> tuple[set[str], set[str]]:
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
                i += 2  # skip the rename/copy source path
    return untracked, changed

mutants_x_working_tree_changes__mutmut['_mutmut_orig'] = x_working_tree_changes__mutmut_orig # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_1'] = x_working_tree_changes__mutmut_1 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_2'] = x_working_tree_changes__mutmut_2 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_3'] = x_working_tree_changes__mutmut_3 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_4'] = x_working_tree_changes__mutmut_4 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_5'] = x_working_tree_changes__mutmut_5 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_6'] = x_working_tree_changes__mutmut_6 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_7'] = x_working_tree_changes__mutmut_7 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_8'] = x_working_tree_changes__mutmut_8 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_9'] = x_working_tree_changes__mutmut_9 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_10'] = x_working_tree_changes__mutmut_10 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_11'] = x_working_tree_changes__mutmut_11 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_12'] = x_working_tree_changes__mutmut_12 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_13'] = x_working_tree_changes__mutmut_13 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_14'] = x_working_tree_changes__mutmut_14 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_15'] = x_working_tree_changes__mutmut_15 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_16'] = x_working_tree_changes__mutmut_16 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_17'] = x_working_tree_changes__mutmut_17 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_18'] = x_working_tree_changes__mutmut_18 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_19'] = x_working_tree_changes__mutmut_19 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_20'] = x_working_tree_changes__mutmut_20 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_21'] = x_working_tree_changes__mutmut_21 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_22'] = x_working_tree_changes__mutmut_22 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_23'] = x_working_tree_changes__mutmut_23 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_24'] = x_working_tree_changes__mutmut_24 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_25'] = x_working_tree_changes__mutmut_25 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_26'] = x_working_tree_changes__mutmut_26 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_27'] = x_working_tree_changes__mutmut_27 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_28'] = x_working_tree_changes__mutmut_28 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_29'] = x_working_tree_changes__mutmut_29 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_30'] = x_working_tree_changes__mutmut_30 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_31'] = x_working_tree_changes__mutmut_31 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_32'] = x_working_tree_changes__mutmut_32 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_33'] = x_working_tree_changes__mutmut_33 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_34'] = x_working_tree_changes__mutmut_34 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_35'] = x_working_tree_changes__mutmut_35 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_36'] = x_working_tree_changes__mutmut_36 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_37'] = x_working_tree_changes__mutmut_37 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_38'] = x_working_tree_changes__mutmut_38 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_39'] = x_working_tree_changes__mutmut_39 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_40'] = x_working_tree_changes__mutmut_40 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_41'] = x_working_tree_changes__mutmut_41 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_42'] = x_working_tree_changes__mutmut_42 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_43'] = x_working_tree_changes__mutmut_43 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_44'] = x_working_tree_changes__mutmut_44 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_45'] = x_working_tree_changes__mutmut_45 # type: ignore # mutmut generated
mutants_x_working_tree_changes__mutmut['x_working_tree_changes__mutmut_46'] = x_working_tree_changes__mutmut_46 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__is_allowed_test_file__mutmut)
def _is_allowed_test_file(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_orig(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_1(path: str, tests_dir: str) -> bool:
    p = None
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_2(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(None)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_3(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = None
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_4(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(None)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_5(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = None
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_6(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts or len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_7(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] != base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_8(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) >= len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_9(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = None
    return inside and named


def x__is_allowed_test_file__mutmut_10(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") and p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_11(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") or p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_12(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith(None) and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_13(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("XXtest_XX") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_14(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("TEST_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_15(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix != ".py") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_16(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == "XX.pyXX") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_17(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".PY") or p.name == "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_18(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name != "conftest.py"
    return inside and named


def x__is_allowed_test_file__mutmut_19(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "XXconftest.pyXX"
    return inside and named


def x__is_allowed_test_file__mutmut_20(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "CONFTEST.PY"
    return inside and named


def x__is_allowed_test_file__mutmut_21(path: str, tests_dir: str) -> bool:
    p = PurePosixPath(path)
    base = PurePosixPath(tests_dir)
    inside = p.parts[: len(base.parts)] == base.parts and len(p.parts) > len(base.parts)
    named = (p.name.startswith("test_") and p.suffix == ".py") or p.name == "conftest.py"
    return inside or named

mutants_x__is_allowed_test_file__mutmut['_mutmut_orig'] = x__is_allowed_test_file__mutmut_orig # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_1'] = x__is_allowed_test_file__mutmut_1 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_2'] = x__is_allowed_test_file__mutmut_2 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_3'] = x__is_allowed_test_file__mutmut_3 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_4'] = x__is_allowed_test_file__mutmut_4 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_5'] = x__is_allowed_test_file__mutmut_5 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_6'] = x__is_allowed_test_file__mutmut_6 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_7'] = x__is_allowed_test_file__mutmut_7 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_8'] = x__is_allowed_test_file__mutmut_8 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_9'] = x__is_allowed_test_file__mutmut_9 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_10'] = x__is_allowed_test_file__mutmut_10 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_11'] = x__is_allowed_test_file__mutmut_11 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_12'] = x__is_allowed_test_file__mutmut_12 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_13'] = x__is_allowed_test_file__mutmut_13 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_14'] = x__is_allowed_test_file__mutmut_14 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_15'] = x__is_allowed_test_file__mutmut_15 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_16'] = x__is_allowed_test_file__mutmut_16 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_17'] = x__is_allowed_test_file__mutmut_17 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_18'] = x__is_allowed_test_file__mutmut_18 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_19'] = x__is_allowed_test_file__mutmut_19 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_20'] = x__is_allowed_test_file__mutmut_20 # type: ignore # mutmut generated
mutants_x__is_allowed_test_file__mutmut['x__is_allowed_test_file__mutmut_21'] = x__is_allowed_test_file__mutmut_21 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_prompt__mutmut)
def build_prompt(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_orig(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_1(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = None
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_2(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding=None)
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_3(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="XXutf-8XX")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_4(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="UTF-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_5(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(None) from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_6(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_7(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(None)
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_8(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=None, spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_9(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=None, spec=spec)


def x_build_prompt__mutmut_10(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, spec=None)


def x_build_prompt__mutmut_11(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=spec)


def x_build_prompt__mutmut_12(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec=spec)


def x_build_prompt__mutmut_13(spec_path: Path, tests_dir: str) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StageError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise StageError(f"spec is empty: {spec_path}")
    return PROMPT_TEMPLATE.format(tests_dir=tests_dir, spec_name=spec_path.name, )

mutants_x_build_prompt__mutmut['_mutmut_orig'] = x_build_prompt__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_1'] = x_build_prompt__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_2'] = x_build_prompt__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_3'] = x_build_prompt__mutmut_3 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_4'] = x_build_prompt__mutmut_4 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_5'] = x_build_prompt__mutmut_5 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_6'] = x_build_prompt__mutmut_6 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_7'] = x_build_prompt__mutmut_7 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_8'] = x_build_prompt__mutmut_8 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_9'] = x_build_prompt__mutmut_9 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_10'] = x_build_prompt__mutmut_10 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_11'] = x_build_prompt__mutmut_11 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_12'] = x_build_prompt__mutmut_12 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_13'] = x_build_prompt__mutmut_13 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_write_tests__mutmut)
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


def x_write_tests__mutmut_orig(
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


def x_write_tests__mutmut_1(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "XXtestsXX",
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


def x_write_tests__mutmut_2(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "TESTS",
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


def x_write_tests__mutmut_3(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = None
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


def x_write_tests__mutmut_4(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(None)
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


def x_write_tests__mutmut_5(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked and changed:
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


def x_write_tests__mutmut_6(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError(None)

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


def x_write_tests__mutmut_7(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError("XXworking tree must be clean before the test writer runsXX")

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


def x_write_tests__mutmut_8(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError("WORKING TREE MUST BE CLEAN BEFORE THE TEST WRITER RUNS")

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


def x_write_tests__mutmut_9(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError("working tree must be clean before the test writer runs")

    prompt = None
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


def x_write_tests__mutmut_10(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError("working tree must be clean before the test writer runs")

    prompt = build_prompt(None, tests_dir)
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


def x_write_tests__mutmut_11(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError("working tree must be clean before the test writer runs")

    prompt = build_prompt(spec_path, None)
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


def x_write_tests__mutmut_12(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError("working tree must be clean before the test writer runs")

    prompt = build_prompt(tests_dir)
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


def x_write_tests__mutmut_13(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> WriteTestsResult:
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise StageError("working tree must be clean before the test writer runs")

    prompt = build_prompt(spec_path, )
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


def x_write_tests__mutmut_14(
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
    name, command = None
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


def x_write_tests__mutmut_15(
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
    name, command = config.command_for(None)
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


def x_write_tests__mutmut_16(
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
    name, command = config.command_for("XXtest_writerXX")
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


def x_write_tests__mutmut_17(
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
    name, command = config.command_for("TEST_WRITER")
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


def x_write_tests__mutmut_18(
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
    result = None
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


def x_write_tests__mutmut_19(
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
    result = run_agent(None, command, prompt, root, timeout)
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


def x_write_tests__mutmut_20(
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
    result = run_agent(name, None, prompt, root, timeout)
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


def x_write_tests__mutmut_21(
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
    result = run_agent(name, command, None, root, timeout)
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


def x_write_tests__mutmut_22(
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
    result = run_agent(name, command, prompt, None, timeout)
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


def x_write_tests__mutmut_23(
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
    result = run_agent(name, command, prompt, root, None)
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


def x_write_tests__mutmut_24(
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
    result = run_agent(command, prompt, root, timeout)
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


def x_write_tests__mutmut_25(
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
    result = run_agent(name, prompt, root, timeout)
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


def x_write_tests__mutmut_26(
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
    result = run_agent(name, command, root, timeout)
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


def x_write_tests__mutmut_27(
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
    result = run_agent(name, command, prompt, timeout)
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


def x_write_tests__mutmut_28(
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
    result = run_agent(name, command, prompt, root, )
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


def x_write_tests__mutmut_29(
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
    if result.ok:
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


def x_write_tests__mutmut_30(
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
        detail = None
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


def x_write_tests__mutmut_31(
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
        detail = result.stderr.strip()[-500:] and "no error output"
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


def x_write_tests__mutmut_32(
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
        detail = result.stderr.strip()[+500:] or "no error output"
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


def x_write_tests__mutmut_33(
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
        detail = result.stderr.strip()[-501:] or "no error output"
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


def x_write_tests__mutmut_34(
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
        detail = result.stderr.strip()[-500:] or "XXno error outputXX"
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


def x_write_tests__mutmut_35(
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
        detail = result.stderr.strip()[-500:] or "NO ERROR OUTPUT"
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


def x_write_tests__mutmut_36(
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
        raise StageError(None)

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


def x_write_tests__mutmut_37(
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

    untracked, changed = None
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


def x_write_tests__mutmut_38(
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

    untracked, changed = working_tree_changes(None)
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


def x_write_tests__mutmut_39(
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
            None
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


def x_write_tests__mutmut_40(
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
            "test writer modified or deleted existing files: " - ", ".join(sorted(changed))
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


def x_write_tests__mutmut_41(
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
            "XXtest writer modified or deleted existing files: XX" + ", ".join(sorted(changed))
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


def x_write_tests__mutmut_42(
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
            "TEST WRITER MODIFIED OR DELETED EXISTING FILES: " + ", ".join(sorted(changed))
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


def x_write_tests__mutmut_43(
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
            "test writer modified or deleted existing files: " + ", ".join(None)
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


def x_write_tests__mutmut_44(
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
            "test writer modified or deleted existing files: " + "XX, XX".join(sorted(changed))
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


def x_write_tests__mutmut_45(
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
            "test writer modified or deleted existing files: " + ", ".join(sorted(None))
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


def x_write_tests__mutmut_46(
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
    outside = None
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


def x_write_tests__mutmut_47(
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
    outside = sorted(None)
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


def x_write_tests__mutmut_48(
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
    outside = sorted(p for p in untracked if _is_allowed_test_file(p, tests_dir))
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


def x_write_tests__mutmut_49(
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
    outside = sorted(p for p in untracked if not _is_allowed_test_file(None, tests_dir))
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


def x_write_tests__mutmut_50(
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
    outside = sorted(p for p in untracked if not _is_allowed_test_file(p, None))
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


def x_write_tests__mutmut_51(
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
    outside = sorted(p for p in untracked if not _is_allowed_test_file(tests_dir))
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


def x_write_tests__mutmut_52(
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
    outside = sorted(p for p in untracked if not _is_allowed_test_file(p, ))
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


def x_write_tests__mutmut_53(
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
        raise StageError(None)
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


def x_write_tests__mutmut_54(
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
        raise StageError("test writer created files outside the rules: " - ", ".join(outside))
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


def x_write_tests__mutmut_55(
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
        raise StageError("XXtest writer created files outside the rules: XX" + ", ".join(outside))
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


def x_write_tests__mutmut_56(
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
        raise StageError("TEST WRITER CREATED FILES OUTSIDE THE RULES: " + ", ".join(outside))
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


def x_write_tests__mutmut_57(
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
        raise StageError("test writer created files outside the rules: " + ", ".join(None))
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


def x_write_tests__mutmut_58(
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
        raise StageError("test writer created files outside the rules: " + "XX, XX".join(outside))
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


def x_write_tests__mutmut_59(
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
    new_tests = None
    if not new_tests:
        raise StageError(f"test writer '{name}' did not add any test files")

    red = _run([sys.executable, "-m", "pytest", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_60(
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
    new_tests = sorted(None)
    if not new_tests:
        raise StageError(f"test writer '{name}' did not add any test files")

    red = _run([sys.executable, "-m", "pytest", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_61(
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
    if new_tests:
        raise StageError(f"test writer '{name}' did not add any test files")

    red = _run([sys.executable, "-m", "pytest", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_62(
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
        raise StageError(None)

    red = _run([sys.executable, "-m", "pytest", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_63(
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

    red = None
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_64(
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

    red = _run(None, root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_65(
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

    red = _run([sys.executable, "-m", "pytest", "-q", *new_tests], None)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_66(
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

    red = _run(root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_67(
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

    red = _run([sys.executable, "-m", "pytest", "-q", *new_tests], )
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_68(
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

    red = _run([sys.executable, "XX-mXX", "pytest", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_69(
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

    red = _run([sys.executable, "-M", "pytest", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_70(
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

    red = _run([sys.executable, "-m", "XXpytestXX", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_71(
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

    red = _run([sys.executable, "-m", "PYTEST", "-q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_72(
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

    red = _run([sys.executable, "-m", "pytest", "XX-qXX", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_73(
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

    red = _run([sys.executable, "-m", "pytest", "-Q", *new_tests], root)
    if red.returncode == 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_74(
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
    if red.returncode != 0:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_75(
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
    if red.returncode == 1:
        raise StageError("the new tests already pass, so they cannot prove the feature works")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_76(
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
        raise StageError(None)
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_77(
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
        raise StageError("XXthe new tests already pass, so they cannot prove the feature worksXX")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_78(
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
        raise StageError("THE NEW TESTS ALREADY PASS, SO THEY CANNOT PROVE THE FEATURE WORKS")
    if red.returncode not in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_79(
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
    if red.returncode in (PYTEST_TESTS_FAILED, PYTEST_COLLECTION_ERROR):
        raise StageError(f"pytest could not run the new tests (exit {red.returncode})")

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_80(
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
        raise StageError(None)

    lock = lockfile.add_to_lock([root / p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_81(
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

    lock = None
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_82(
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

    lock = lockfile.add_to_lock(None, root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_83(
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

    lock = lockfile.add_to_lock([root / p for p in new_tests], None)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_84(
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

    lock = lockfile.add_to_lock(root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_85(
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

    lock = lockfile.add_to_lock([root / p for p in new_tests], )
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_86(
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

    lock = lockfile.add_to_lock([root * p for p in new_tests], root)
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_87(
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
    return WriteTestsResult(agent=None, new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_88(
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
    return WriteTestsResult(agent=name, new_tests=None, lock=lock)


def x_write_tests__mutmut_89(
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
    return WriteTestsResult(agent=name, new_tests=new_tests, lock=None)


def x_write_tests__mutmut_90(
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
    return WriteTestsResult(new_tests=new_tests, lock=lock)


def x_write_tests__mutmut_91(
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
    return WriteTestsResult(agent=name, lock=lock)


def x_write_tests__mutmut_92(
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
    return WriteTestsResult(agent=name, new_tests=new_tests, )

mutants_x_write_tests__mutmut['_mutmut_orig'] = x_write_tests__mutmut_orig # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_1'] = x_write_tests__mutmut_1 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_2'] = x_write_tests__mutmut_2 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_3'] = x_write_tests__mutmut_3 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_4'] = x_write_tests__mutmut_4 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_5'] = x_write_tests__mutmut_5 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_6'] = x_write_tests__mutmut_6 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_7'] = x_write_tests__mutmut_7 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_8'] = x_write_tests__mutmut_8 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_9'] = x_write_tests__mutmut_9 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_10'] = x_write_tests__mutmut_10 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_11'] = x_write_tests__mutmut_11 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_12'] = x_write_tests__mutmut_12 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_13'] = x_write_tests__mutmut_13 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_14'] = x_write_tests__mutmut_14 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_15'] = x_write_tests__mutmut_15 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_16'] = x_write_tests__mutmut_16 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_17'] = x_write_tests__mutmut_17 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_18'] = x_write_tests__mutmut_18 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_19'] = x_write_tests__mutmut_19 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_20'] = x_write_tests__mutmut_20 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_21'] = x_write_tests__mutmut_21 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_22'] = x_write_tests__mutmut_22 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_23'] = x_write_tests__mutmut_23 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_24'] = x_write_tests__mutmut_24 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_25'] = x_write_tests__mutmut_25 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_26'] = x_write_tests__mutmut_26 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_27'] = x_write_tests__mutmut_27 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_28'] = x_write_tests__mutmut_28 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_29'] = x_write_tests__mutmut_29 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_30'] = x_write_tests__mutmut_30 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_31'] = x_write_tests__mutmut_31 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_32'] = x_write_tests__mutmut_32 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_33'] = x_write_tests__mutmut_33 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_34'] = x_write_tests__mutmut_34 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_35'] = x_write_tests__mutmut_35 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_36'] = x_write_tests__mutmut_36 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_37'] = x_write_tests__mutmut_37 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_38'] = x_write_tests__mutmut_38 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_39'] = x_write_tests__mutmut_39 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_40'] = x_write_tests__mutmut_40 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_41'] = x_write_tests__mutmut_41 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_42'] = x_write_tests__mutmut_42 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_43'] = x_write_tests__mutmut_43 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_44'] = x_write_tests__mutmut_44 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_45'] = x_write_tests__mutmut_45 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_46'] = x_write_tests__mutmut_46 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_47'] = x_write_tests__mutmut_47 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_48'] = x_write_tests__mutmut_48 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_49'] = x_write_tests__mutmut_49 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_50'] = x_write_tests__mutmut_50 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_51'] = x_write_tests__mutmut_51 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_52'] = x_write_tests__mutmut_52 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_53'] = x_write_tests__mutmut_53 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_54'] = x_write_tests__mutmut_54 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_55'] = x_write_tests__mutmut_55 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_56'] = x_write_tests__mutmut_56 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_57'] = x_write_tests__mutmut_57 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_58'] = x_write_tests__mutmut_58 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_59'] = x_write_tests__mutmut_59 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_60'] = x_write_tests__mutmut_60 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_61'] = x_write_tests__mutmut_61 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_62'] = x_write_tests__mutmut_62 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_63'] = x_write_tests__mutmut_63 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_64'] = x_write_tests__mutmut_64 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_65'] = x_write_tests__mutmut_65 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_66'] = x_write_tests__mutmut_66 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_67'] = x_write_tests__mutmut_67 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_68'] = x_write_tests__mutmut_68 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_69'] = x_write_tests__mutmut_69 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_70'] = x_write_tests__mutmut_70 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_71'] = x_write_tests__mutmut_71 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_72'] = x_write_tests__mutmut_72 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_73'] = x_write_tests__mutmut_73 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_74'] = x_write_tests__mutmut_74 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_75'] = x_write_tests__mutmut_75 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_76'] = x_write_tests__mutmut_76 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_77'] = x_write_tests__mutmut_77 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_78'] = x_write_tests__mutmut_78 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_79'] = x_write_tests__mutmut_79 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_80'] = x_write_tests__mutmut_80 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_81'] = x_write_tests__mutmut_81 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_82'] = x_write_tests__mutmut_82 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_83'] = x_write_tests__mutmut_83 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_84'] = x_write_tests__mutmut_84 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_85'] = x_write_tests__mutmut_85 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_86'] = x_write_tests__mutmut_86 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_87'] = x_write_tests__mutmut_87 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_88'] = x_write_tests__mutmut_88 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_89'] = x_write_tests__mutmut_89 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_90'] = x_write_tests__mutmut_90 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_91'] = x_write_tests__mutmut_91 # type: ignore # mutmut generated
mutants_x_write_tests__mutmut['x_write_tests__mutmut_92'] = x_write_tests__mutmut_92 # type: ignore # mutmut generated
