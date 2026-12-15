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


class RunError(AstackError):
    """Raised when the orchestrator cannot complete the pipeline."""


@dataclass(frozen=True)
class RunResult:
    write_tests: WriteTestsResult
    build: BuildResult
    review: ReviewResult


def _git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 S607  # nosemgrep
        ["git", *args],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def _commit_stage(root: Path, message: str) -> None:
    """Stage all changes and commit. Raises RunError on failure."""
    add = _git(root, "add", "-A")
    if add.returncode != 0:
        raise RunError(f"git add failed: {add.stderr.strip()}")
    commit = _git(root, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        raise RunError(f"git commit failed: {commit.stderr.strip()}")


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
