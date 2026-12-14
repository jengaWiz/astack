from __future__ import annotations

import sys
from pathlib import Path

import pytest

from astack.agents import AgentError, build_argv, run_agent


def test_prompt_is_a_single_argument() -> None:
    prompt = "line one; rm -rf / && echo $HOME"
    assert build_argv(["tool", "-p", "{prompt}"], prompt) == ["tool", "-p", prompt]


def test_runs_agent_and_captures_output(tmp_path: Path) -> None:
    command = [sys.executable, "-c", "import sys; print(sys.argv[1])", "{prompt}"]
    result = run_agent("echo", command, "hello", tmp_path)
    assert result.ok
    assert result.stdout.strip() == "hello"


def test_nonzero_exit_is_reported(tmp_path: Path) -> None:
    command = [sys.executable, "-c", "import sys; sys.exit(3)", "{prompt}"]
    result = run_agent("fail", command, "x", tmp_path)
    assert not result.ok
    assert result.returncode == 3


def test_missing_cli_raises(tmp_path: Path) -> None:
    with pytest.raises(AgentError, match="not on PATH"):
        run_agent("ghost", ["definitely-not-installed-xyz", "{prompt}"], "x", tmp_path)


def test_timeout_raises(tmp_path: Path) -> None:
    command = [sys.executable, "-c", "import time; time.sleep(5)", "{prompt}"]
    with pytest.raises(AgentError, match="timed out"):
        run_agent("slow", command, "x", tmp_path, timeout=1)
