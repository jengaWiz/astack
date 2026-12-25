"""End-to-end orchestrator: write-tests → build → review.

Chains the three agent stages in order, committing after each stage so
the next stage starts from a clean tree.
"""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path

from astack.agents import DEFAULT_TIMEOUT_SECONDS
from astack.build import BuildResult, build
from astack.config import Config
from astack.errors import AstackError
from astack.review import ReviewResult, review
from astack.write_tests import WriteTestsResult, write_tests
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class RunError(AstackError):
    """Raised when the orchestrator cannot complete the pipeline."""


@dataclass(frozen=True)
class RunResult:
    write_tests: WriteTestsResult
    build: BuildResult
    review: ReviewResult
mutants_x__git__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__git__mutmut)
def _git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def x__git__mutmut_orig(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def x__git__mutmut_1(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        None,  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def x__git__mutmut_2(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=None,
        capture_output=True,
        text=True,
        check=False,
    )


def x__git__mutmut_3(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=None,
        text=True,
        check=False,
    )


def x__git__mutmut_4(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=None,
        check=False,
    )


def x__git__mutmut_5(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=None,
    )


def x__git__mutmut_6(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def x__git__mutmut_7(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        capture_output=True,
        text=True,
        check=False,
    )


def x__git__mutmut_8(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        text=True,
        check=False,
    )


def x__git__mutmut_9(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        check=False,
    )


def x__git__mutmut_10(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        )


def x__git__mutmut_11(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["XXgitXX", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def x__git__mutmut_12(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["GIT", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def x__git__mutmut_13(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=False,
        text=True,
        check=False,
    )


def x__git__mutmut_14(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=False,
        check=False,
    )


def x__git__mutmut_15(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    )

mutants_x__git__mutmut['_mutmut_orig'] = x__git__mutmut_orig # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_1'] = x__git__mutmut_1 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_2'] = x__git__mutmut_2 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_3'] = x__git__mutmut_3 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_4'] = x__git__mutmut_4 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_5'] = x__git__mutmut_5 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_6'] = x__git__mutmut_6 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_7'] = x__git__mutmut_7 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_8'] = x__git__mutmut_8 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_9'] = x__git__mutmut_9 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_10'] = x__git__mutmut_10 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_11'] = x__git__mutmut_11 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_12'] = x__git__mutmut_12 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_13'] = x__git__mutmut_13 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_14'] = x__git__mutmut_14 # type: ignore # mutmut generated
mutants_x__git__mutmut['x__git__mutmut_15'] = x__git__mutmut_15 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__commit_stage__mutmut)
def _commit_stage(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_orig(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_1(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = None
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_2(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(None, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_3(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, None, "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_4(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", None)
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_5(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git("add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_6(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_7(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", )
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_8(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "XXaddXX", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_9(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "ADD", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_10(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "XX-AXX")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_11(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-a")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_12(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode == 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_13(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 1:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_14(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(None)
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_15(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = None
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_16(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(None, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_17(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, None, "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_18(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", None, "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_19(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", None, message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_20(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", None)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_21(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git("commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_22(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_23(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_24(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_25(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", )
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_26(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "XXcommitXX", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_27(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "COMMIT", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_28(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "XX-qXX", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_29(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-Q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_30(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "XX-mXX", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_31(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-M", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_32(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode == 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_33(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 1:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


def x__commit_stage__mutmut_34(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(None)

mutants_x__commit_stage__mutmut['_mutmut_orig'] = x__commit_stage__mutmut_orig # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_1'] = x__commit_stage__mutmut_1 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_2'] = x__commit_stage__mutmut_2 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_3'] = x__commit_stage__mutmut_3 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_4'] = x__commit_stage__mutmut_4 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_5'] = x__commit_stage__mutmut_5 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_6'] = x__commit_stage__mutmut_6 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_7'] = x__commit_stage__mutmut_7 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_8'] = x__commit_stage__mutmut_8 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_9'] = x__commit_stage__mutmut_9 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_10'] = x__commit_stage__mutmut_10 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_11'] = x__commit_stage__mutmut_11 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_12'] = x__commit_stage__mutmut_12 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_13'] = x__commit_stage__mutmut_13 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_14'] = x__commit_stage__mutmut_14 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_15'] = x__commit_stage__mutmut_15 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_16'] = x__commit_stage__mutmut_16 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_17'] = x__commit_stage__mutmut_17 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_18'] = x__commit_stage__mutmut_18 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_19'] = x__commit_stage__mutmut_19 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_20'] = x__commit_stage__mutmut_20 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_21'] = x__commit_stage__mutmut_21 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_22'] = x__commit_stage__mutmut_22 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_23'] = x__commit_stage__mutmut_23 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_24'] = x__commit_stage__mutmut_24 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_25'] = x__commit_stage__mutmut_25 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_26'] = x__commit_stage__mutmut_26 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_27'] = x__commit_stage__mutmut_27 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_28'] = x__commit_stage__mutmut_28 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_29'] = x__commit_stage__mutmut_29 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_30'] = x__commit_stage__mutmut_30 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_31'] = x__commit_stage__mutmut_31 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_32'] = x__commit_stage__mutmut_32 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_33'] = x__commit_stage__mutmut_33 # type: ignore # mutmut generated
mutants_x__commit_stage__mutmut['x__commit_stage__mutmut_34'] = x__commit_stage__mutmut_34 # type: ignore # mutmut generated
mutants_x_run__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run__mutmut)
def run(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_orig(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_1(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "XXtestsXX",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_2(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "TESTS",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_3(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "XXmainXX",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_4(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "MAIN",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_5(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = None
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_6(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(None, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_7(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, None, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_8(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, None, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_9(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, None, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_10(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, None)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_11(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_12(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_13(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_14(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_15(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, )
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_16(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(None, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_17(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, None)

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_18(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_19(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, )

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_20(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = None
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_21(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(None, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_22(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, None, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_23(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, None, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_24(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, None)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_25(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_26(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_27(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_28(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, )
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_29(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(None, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_30(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, None)

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_31(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_32(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, )

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_33(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = None

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_34(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(None, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_35(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, None, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_36(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, None, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_37(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=None, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_38(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=None)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_39(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_40(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_41(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_42(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_43(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, )

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_44(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=None,
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_45(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=None,
        review=review_result,
    )


def x_run__mutmut_46(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        review=None,
    )


def x_run__mutmut_47(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        build=build_result,
        review=review_result,
    )


def x_run__mutmut_48(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        review=review_result,
    )


def x_run__mutmut_49(
    spec_path: Path,
    root: Path,
    config: Config,
    tests_dir: str = "tests",
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> RunResult:
    """Run the full pipeline: write-tests → build → review."""
    # Stage 2: write tests
    wt_result = write_tests(spec_path, root, config, tests_dir, timeout)
    _commit_stage(root, f"test: add tests from {spec_path.name}")

    # Stage 3: build
    build_result = build(spec_path, root, config, timeout)
    _commit_stage(root, f"feat: implement {spec_path.name}")

    # Stage 5: review (uses git diff against base)
    review_result = review(spec_path, root, config, base=base, timeout=timeout)

    return RunResult(
        write_tests=wt_result,
        build=build_result,
        )

mutants_x_run__mutmut['_mutmut_orig'] = x_run__mutmut_orig # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_1'] = x_run__mutmut_1 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_2'] = x_run__mutmut_2 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_3'] = x_run__mutmut_3 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_4'] = x_run__mutmut_4 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_5'] = x_run__mutmut_5 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_6'] = x_run__mutmut_6 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_7'] = x_run__mutmut_7 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_8'] = x_run__mutmut_8 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_9'] = x_run__mutmut_9 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_10'] = x_run__mutmut_10 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_11'] = x_run__mutmut_11 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_12'] = x_run__mutmut_12 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_13'] = x_run__mutmut_13 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_14'] = x_run__mutmut_14 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_15'] = x_run__mutmut_15 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_16'] = x_run__mutmut_16 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_17'] = x_run__mutmut_17 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_18'] = x_run__mutmut_18 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_19'] = x_run__mutmut_19 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_20'] = x_run__mutmut_20 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_21'] = x_run__mutmut_21 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_22'] = x_run__mutmut_22 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_23'] = x_run__mutmut_23 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_24'] = x_run__mutmut_24 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_25'] = x_run__mutmut_25 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_26'] = x_run__mutmut_26 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_27'] = x_run__mutmut_27 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_28'] = x_run__mutmut_28 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_29'] = x_run__mutmut_29 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_30'] = x_run__mutmut_30 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_31'] = x_run__mutmut_31 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_32'] = x_run__mutmut_32 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_33'] = x_run__mutmut_33 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_34'] = x_run__mutmut_34 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_35'] = x_run__mutmut_35 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_36'] = x_run__mutmut_36 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_37'] = x_run__mutmut_37 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_38'] = x_run__mutmut_38 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_39'] = x_run__mutmut_39 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_40'] = x_run__mutmut_40 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_41'] = x_run__mutmut_41 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_42'] = x_run__mutmut_42 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_43'] = x_run__mutmut_43 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_44'] = x_run__mutmut_44 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_45'] = x_run__mutmut_45 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_46'] = x_run__mutmut_46 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_47'] = x_run__mutmut_47 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_48'] = x_run__mutmut_48 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_49'] = x_run__mutmut_49 # type: ignore # mutmut generated
