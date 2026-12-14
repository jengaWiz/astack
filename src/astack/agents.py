"""Run coding agents headlessly through their command-line interfaces."""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from astack.config import PROMPT_PLACEHOLDER
from astack.errors import AstackError

DEFAULT_TIMEOUT_SECONDS = 1800


class AgentError(AstackError):
    """Raised when an agent cannot be started or does not finish."""


@dataclass(frozen=True)
class AgentResult:
    agent: str
    returncode: int
    stdout: str
    stderr: str

    @property
    def ok(self) -> bool:
        return self.returncode == 0


def build_argv(command: list[str], prompt: str) -> list[str]:
    """Substitute the prompt for its placeholder. The prompt is one argument, never shell text."""
    return [prompt if part == PROMPT_PLACEHOLDER else part for part in command]


def run_agent(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(command, prompt)
    if shutil.which(argv[0]) is None:
        raise AgentError(f"agent '{name}' is not available: '{argv[0]}' is not on PATH")
    try:
        # No shell is involved; argv comes from validated config plus one prompt argument.
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            argv,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)
