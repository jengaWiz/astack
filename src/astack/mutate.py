"""Mutation testing gate: run mutmut and enforce a minimum mutation score.

A surviving mutant means a code change the tests do not catch. The mutation
score (killed / total) measures how thoroughly the tests exercise the code.
This gate rejects builds whose score falls below a configurable threshold.
"""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from astack.errors import AstackError

DEFAULT_THRESHOLD = 80.0
DEFAULT_TIMEOUT_SECONDS = 600


class MutationError(AstackError):
    """Raised when the mutation testing gate fails."""


@dataclass(frozen=True)
class MutationResult:
    killed: int
    survived: int
    total: int
    score: float
    threshold: float
    survivors: list[str]

    @property
    def passed(self) -> bool:
        return self.score >= self.threshold


def _run_mutmut(
    root: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> subprocess.CompletedProcess[str]:
    """Run mutmut. Config (paths, test args) comes from pyproject.toml."""
    argv = [sys.executable, "-m", "mutmut", "run"]
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv,
        cwd=root,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )


def _get_results(root: Path) -> subprocess.CompletedProcess[str]:
    """Get mutmut results as JSON."""
    return subprocess.run(  # noqa: S603  # nosemgrep
        [sys.executable, "-m", "mutmut", "results", "--all", "true"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def _parse_results_output(output: str) -> tuple[int, int, list[str]]:
    """Parse `mutmut results --all true` output."""
    killed = 0
    survived = 0
    survivors: list[str] = []

    for line in output.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if "KILLED" in stripped.upper():
            killed += 1
        elif "SURVIVED" in stripped.upper() or "NOT_KILLED" in stripped.upper():
            survived += 1
            survivors.append(stripped)

    return killed, survived, survivors


def mutate(
    root: Path,
    threshold: float = DEFAULT_THRESHOLD,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> MutationResult:
    """Run mutation testing and return results.

    Raises MutationError if mutmut cannot run. Returns MutationResult
    with score and pass/fail even if score is below threshold (the caller
    decides whether to treat that as fatal).
    """
    try:
        proc = _run_mutmut(root, timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        raise MutationError(f"mutmut timed out after {timeout}s") from exc

    results_proc = _get_results(root)
    if results_proc.returncode != 0 and not results_proc.stdout.strip():
        detail = (proc.stderr + results_proc.stderr).strip()[-500:] or "no output"
        raise MutationError(f"mutmut failed: {detail}")

    output = results_proc.stdout
    killed, survived, survivors = _parse_results_output(output)

    total = killed + survived
    score = (killed / total * 100.0) if total > 0 else 100.0

    return MutationResult(
        killed=killed,
        survived=survived,
        total=total,
        score=round(score, 1),
        threshold=threshold,
        survivors=survivors,
    )
