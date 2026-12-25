"""Run coding agents headlessly through their command-line interfaces."""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from astack.config import PROMPT_PLACEHOLDER
from astack.errors import AstackError

DEFAULT_TIMEOUT_SECONDS = 1800
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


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
mutants_x_build_argv__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_argv__mutmut)
def build_argv(command: list[str], prompt: str) -> list[str]:
    """Substitute the prompt for its placeholder. The prompt is one argument, never shell text."""
    return [prompt if part == PROMPT_PLACEHOLDER else part for part in command]


def x_build_argv__mutmut_orig(command: list[str], prompt: str) -> list[str]:
    """Substitute the prompt for its placeholder. The prompt is one argument, never shell text."""
    return [prompt if part == PROMPT_PLACEHOLDER else part for part in command]


def x_build_argv__mutmut_1(command: list[str], prompt: str) -> list[str]:
    """Substitute the prompt for its placeholder. The prompt is one argument, never shell text."""
    return [prompt if (part == PROMPT_PLACEHOLDER) and False else part for part in command]


def x_build_argv__mutmut_2(command: list[str], prompt: str) -> list[str]:
    """Substitute the prompt for its placeholder. The prompt is one argument, never shell text."""
    return [prompt if (part == PROMPT_PLACEHOLDER) or True else part for part in command]


def x_build_argv__mutmut_3(command: list[str], prompt: str) -> list[str]:
    """Substitute the prompt for its placeholder. The prompt is one argument, never shell text."""
    return [prompt if part != PROMPT_PLACEHOLDER else part for part in command]

mutants_x_build_argv__mutmut['_mutmut_orig'] = x_build_argv__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_argv__mutmut['x_build_argv__mutmut_1'] = x_build_argv__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_argv__mutmut['x_build_argv__mutmut_2'] = x_build_argv__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_argv__mutmut['x_build_argv__mutmut_3'] = x_build_argv__mutmut_3 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run_agent__mutmut)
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


def x_run_agent__mutmut_orig(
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


def x_run_agent__mutmut_1(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = None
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


def x_run_agent__mutmut_2(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(None, prompt)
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


def x_run_agent__mutmut_3(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(command, None)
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


def x_run_agent__mutmut_4(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(prompt)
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


def x_run_agent__mutmut_5(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(command, )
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


def x_run_agent__mutmut_6(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(command, prompt)
    if shutil.which(None) is None:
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


def x_run_agent__mutmut_7(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(command, prompt)
    if shutil.which(argv[1]) is None:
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


def x_run_agent__mutmut_8(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(command, prompt)
    if shutil.which(argv[0]) is not None:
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


def x_run_agent__mutmut_9(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(command, prompt)
    if shutil.which(argv[0]) is None:
        raise AgentError(None)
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


def x_run_agent__mutmut_10(
    name: str,
    command: list[str],
    prompt: str,
    cwd: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> AgentResult:
    argv = build_argv(command, prompt)
    if shutil.which(argv[0]) is None:
        raise AgentError(f"agent '{name}' is not available: '{argv[1]}' is not on PATH")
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


def x_run_agent__mutmut_11(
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
        proc = None
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_12(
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
            None,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_13(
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
            cwd=None,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_14(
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
            capture_output=None,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_15(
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
            text=None,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_16(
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
            timeout=None,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_17(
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
            check=None,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_18(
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
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_19(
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
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_20(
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
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_21(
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
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_22(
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
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_23(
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
            )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_24(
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
            capture_output=False,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_25(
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
            text=False,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_26(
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
            check=True,
        )
    except subprocess.TimeoutExpired as exc:
        raise AgentError(f"agent '{name}' timed out after {timeout}s") from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_27(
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
        raise AgentError(None) from exc
    return AgentResult(name, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_28(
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
    return AgentResult(None, proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_29(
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
    return AgentResult(name, None, proc.stdout, proc.stderr)


def x_run_agent__mutmut_30(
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
    return AgentResult(name, proc.returncode, None, proc.stderr)


def x_run_agent__mutmut_31(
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
    return AgentResult(name, proc.returncode, proc.stdout, None)


def x_run_agent__mutmut_32(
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
    return AgentResult(proc.returncode, proc.stdout, proc.stderr)


def x_run_agent__mutmut_33(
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
    return AgentResult(name, proc.stdout, proc.stderr)


def x_run_agent__mutmut_34(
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
    return AgentResult(name, proc.returncode, proc.stderr)


def x_run_agent__mutmut_35(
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
    return AgentResult(name, proc.returncode, proc.stdout, )

mutants_x_run_agent__mutmut['_mutmut_orig'] = x_run_agent__mutmut_orig # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_1'] = x_run_agent__mutmut_1 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_2'] = x_run_agent__mutmut_2 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_3'] = x_run_agent__mutmut_3 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_4'] = x_run_agent__mutmut_4 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_5'] = x_run_agent__mutmut_5 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_6'] = x_run_agent__mutmut_6 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_7'] = x_run_agent__mutmut_7 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_8'] = x_run_agent__mutmut_8 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_9'] = x_run_agent__mutmut_9 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_10'] = x_run_agent__mutmut_10 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_11'] = x_run_agent__mutmut_11 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_12'] = x_run_agent__mutmut_12 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_13'] = x_run_agent__mutmut_13 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_14'] = x_run_agent__mutmut_14 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_15'] = x_run_agent__mutmut_15 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_16'] = x_run_agent__mutmut_16 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_17'] = x_run_agent__mutmut_17 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_18'] = x_run_agent__mutmut_18 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_19'] = x_run_agent__mutmut_19 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_20'] = x_run_agent__mutmut_20 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_21'] = x_run_agent__mutmut_21 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_22'] = x_run_agent__mutmut_22 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_23'] = x_run_agent__mutmut_23 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_24'] = x_run_agent__mutmut_24 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_25'] = x_run_agent__mutmut_25 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_26'] = x_run_agent__mutmut_26 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_27'] = x_run_agent__mutmut_27 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_28'] = x_run_agent__mutmut_28 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_29'] = x_run_agent__mutmut_29 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_30'] = x_run_agent__mutmut_30 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_31'] = x_run_agent__mutmut_31 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_32'] = x_run_agent__mutmut_32 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_33'] = x_run_agent__mutmut_33 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_34'] = x_run_agent__mutmut_34 # type: ignore # mutmut generated
mutants_x_run_agent__mutmut['x_run_agent__mutmut_35'] = x_run_agent__mutmut_35 # type: ignore # mutmut generated
