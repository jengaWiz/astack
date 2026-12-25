from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

import pytest

from astack.cli import EXIT_OK, EXIT_VIOLATION, main
from astack.mutate import (
    MutationError,
    MutationResult,
    _parse_results_output,
    mutate,
)

RESULTS_ALL_KILLED = """\
src/astack/lockfile.py:10 - KILLED
src/astack/lockfile.py:15 - KILLED
src/astack/lockfile.py:20 - KILLED
src/astack/config.py:5 - KILLED
"""

RESULTS_SOME_SURVIVED = """\
src/astack/lockfile.py:10 - KILLED
src/astack/lockfile.py:15 - SURVIVED
src/astack/config.py:5 - KILLED
src/astack/config.py:10 - SURVIVED
"""

RESULTS_EMPTY = ""


def _make_completed(stdout: str = "", stderr: str = "", returncode: int = 0) -> object:
    class FakeProc:
        pass

    proc = FakeProc()
    proc.stdout = stdout  # type: ignore[attr-defined]
    proc.stderr = stderr  # type: ignore[attr-defined]
    proc.returncode = returncode  # type: ignore[attr-defined]
    return proc


def test_parse_all_killed() -> None:
    killed, survived, survivors = _parse_results_output(RESULTS_ALL_KILLED)
    assert killed == 4
    assert survived == 0
    assert survivors == []


def test_parse_some_survived() -> None:
    killed, survived, survivors = _parse_results_output(RESULTS_SOME_SURVIVED)
    assert killed == 2
    assert survived == 2
    assert len(survivors) == 2
    assert all("SURVIVED" in s for s in survivors)


def test_parse_empty() -> None:
    killed, survived, survivors = _parse_results_output(RESULTS_EMPTY)
    assert killed == 0
    assert survived == 0
    assert survivors == []


def test_mutation_result_passes_above_threshold() -> None:
    result = MutationResult(
        killed=9, survived=1, total=10, score=90.0, threshold=80.0, survivors=[]
    )
    assert result.passed


def test_mutation_result_fails_below_threshold() -> None:
    result = MutationResult(
        killed=5, survived=5, total=10, score=50.0, threshold=80.0, survivors=[]
    )
    assert not result.passed


def test_mutation_result_at_exact_threshold() -> None:
    result = MutationResult(
        killed=8, survived=2, total=10, score=80.0, threshold=80.0, survivors=[]
    )
    assert result.passed


@patch("astack.mutate._get_results")
@patch("astack.mutate._run_mutmut")
def test_mutate_all_killed(mock_run: object, mock_results: object, tmp_path: Path) -> None:
    from unittest.mock import MagicMock

    mock_run_obj = MagicMock()
    mock_run_obj.returncode = 0
    mock_run_obj.stdout = ""
    mock_run_obj.stderr = ""
    mock_run = mock_run  # type: ignore[assignment]
    mock_run.return_value = mock_run_obj  # type: ignore[union-attr]

    mock_res = MagicMock()
    mock_res.returncode = 0
    mock_res.stdout = RESULTS_ALL_KILLED
    mock_res.stderr = ""
    mock_results.return_value = mock_res  # type: ignore[union-attr]

    result = mutate(tmp_path)
    assert result.killed == 4
    assert result.survived == 0
    assert result.score == 100.0
    assert result.passed


@patch("astack.mutate._get_results")
@patch("astack.mutate._run_mutmut")
def test_mutate_below_threshold(mock_run: object, mock_results: object, tmp_path: Path) -> None:
    from unittest.mock import MagicMock

    mock_run_obj = MagicMock()
    mock_run_obj.returncode = 0
    mock_run_obj.stdout = ""
    mock_run_obj.stderr = ""
    mock_run.return_value = mock_run_obj  # type: ignore[union-attr]

    mock_res = MagicMock()
    mock_res.returncode = 0
    mock_res.stdout = RESULTS_SOME_SURVIVED
    mock_res.stderr = ""
    mock_results.return_value = mock_res  # type: ignore[union-attr]

    result = mutate(tmp_path, threshold=80.0)
    assert result.killed == 2
    assert result.survived == 2
    assert result.score == 50.0
    assert not result.passed


@patch("astack.mutate._get_results")
@patch("astack.mutate._run_mutmut")
def test_mutate_no_mutants(mock_run: object, mock_results: object, tmp_path: Path) -> None:
    from unittest.mock import MagicMock

    mock_run_obj = MagicMock()
    mock_run_obj.returncode = 0
    mock_run_obj.stdout = ""
    mock_run_obj.stderr = ""
    mock_run.return_value = mock_run_obj  # type: ignore[union-attr]

    mock_res = MagicMock()
    mock_res.returncode = 0
    mock_res.stdout = ""
    mock_res.stderr = ""
    mock_results.return_value = mock_res  # type: ignore[union-attr]

    result = mutate(tmp_path)
    assert result.total == 0
    assert result.score == 100.0
    assert result.passed


@patch("astack.mutate._get_results")
@patch("astack.mutate._run_mutmut")
def test_mutate_failure(mock_run: object, mock_results: object, tmp_path: Path) -> None:
    from unittest.mock import MagicMock

    mock_run_obj = MagicMock()
    mock_run_obj.returncode = 1
    mock_run_obj.stdout = ""
    mock_run_obj.stderr = "crash"
    mock_run.return_value = mock_run_obj  # type: ignore[union-attr]

    mock_res = MagicMock()
    mock_res.returncode = 1
    mock_res.stdout = ""
    mock_res.stderr = "no results"
    mock_results.return_value = mock_res  # type: ignore[union-attr]

    with pytest.raises(MutationError, match="mutmut failed"):
        mutate(tmp_path)


@patch("astack.mutate._get_results")
@patch("astack.mutate._run_mutmut")
def test_cli_mutate_pass(
    mock_run: object, mock_results: object, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    from unittest.mock import MagicMock

    mock_run_obj = MagicMock()
    mock_run_obj.returncode = 0
    mock_run_obj.stdout = ""
    mock_run_obj.stderr = ""
    mock_run.return_value = mock_run_obj  # type: ignore[union-attr]

    mock_res = MagicMock()
    mock_res.returncode = 0
    mock_res.stdout = RESULTS_ALL_KILLED
    mock_res.stderr = ""
    mock_results.return_value = mock_res  # type: ignore[union-attr]

    code = main(["--root", str(tmp_path), "mutate"])
    assert code == EXIT_OK
    out = capsys.readouterr().out
    assert "100.0%" in out


@patch("astack.mutate._get_results")
@patch("astack.mutate._run_mutmut")
def test_cli_mutate_fail(
    mock_run: object, mock_results: object, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    from unittest.mock import MagicMock

    mock_run_obj = MagicMock()
    mock_run_obj.returncode = 0
    mock_run_obj.stdout = ""
    mock_run_obj.stderr = ""
    mock_run.return_value = mock_run_obj  # type: ignore[union-attr]

    mock_res = MagicMock()
    mock_res.returncode = 0
    mock_res.stdout = RESULTS_SOME_SURVIVED
    mock_res.stderr = ""
    mock_results.return_value = mock_res  # type: ignore[union-attr]

    code = main(["--root", str(tmp_path), "mutate"])
    assert code == EXIT_VIOLATION
    captured = capsys.readouterr()
    assert "FAIL" in captured.err
    assert "50.0%" in captured.out
