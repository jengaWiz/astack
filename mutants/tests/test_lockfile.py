from __future__ import annotations

import json
from pathlib import Path

import pytest

from astack import lockfile
from astack.cli import EXIT_ERROR, EXIT_OK, EXIT_VIOLATION, main


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    tests = tmp_path / "tests"
    tests.mkdir()
    (tests / "test_a.py").write_text("def test_a():\n    assert 1 == 1\n")
    (tests / "test_b.py").write_text("def test_b():\n    assert 2 == 2\n")
    (tests / "notes.txt").write_text("not a test\n")
    return tmp_path


def lock(repo: Path) -> int:
    return main(["--root", str(repo), "lock", "tests"])


def verify(repo: Path) -> int:
    return main(["--root", str(repo), "verify"])


def test_lock_records_only_python_files(repo: Path) -> None:
    assert lock(repo) == EXIT_OK
    data = json.loads((repo / lockfile.LOCK_PATH).read_text())
    assert data["version"] == lockfile.LOCK_VERSION
    assert sorted(data["files"]) == ["tests/test_a.py", "tests/test_b.py"]


def test_unchanged_tests_pass(repo: Path) -> None:
    lock(repo)
    assert verify(repo) == EXIT_OK


def test_edited_test_fails(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    lock(repo)
    (repo / "tests" / "test_a.py").write_text("def test_a():\n    assert True\n")
    assert verify(repo) == EXIT_VIOLATION
    assert "MODIFIED: tests/test_a.py" in capsys.readouterr().err


def test_deleted_test_fails(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    lock(repo)
    (repo / "tests" / "test_b.py").unlink()
    assert verify(repo) == EXIT_VIOLATION
    assert "MISSING:  tests/test_b.py" in capsys.readouterr().err


def test_new_test_file_is_allowed(repo: Path) -> None:
    lock(repo)
    (repo / "tests" / "test_new.py").write_text("def test_new():\n    assert 3 == 3\n")
    assert verify(repo) == EXIT_OK


def test_missing_lockfile_is_an_error(repo: Path) -> None:
    assert verify(repo) == EXIT_ERROR


def test_malformed_lockfile_is_an_error(repo: Path) -> None:
    path = repo / lockfile.LOCK_PATH
    path.parent.mkdir(parents=True)
    path.write_text("{not json")
    assert verify(repo) == EXIT_ERROR


def test_wrong_version_is_an_error(repo: Path) -> None:
    path = repo / lockfile.LOCK_PATH
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"version": 99, "files": {}}))
    assert verify(repo) == EXIT_ERROR


def test_locked_path_escaping_repo_is_an_error(repo: Path) -> None:
    (repo.parent / "outside.py").write_text("x = 1\n")
    path = repo / lockfile.LOCK_PATH
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"version": 1, "files": {"../outside.py": "0" * 64}}))
    assert verify(repo) == EXIT_ERROR


def test_locking_path_outside_repo_is_an_error(repo: Path) -> None:
    outside = repo.parent / "elsewhere.py"
    outside.write_text("x = 1\n")
    assert main(["--root", str(repo), "lock", str(outside)]) == EXIT_ERROR


def test_locking_nonexistent_path_is_an_error(repo: Path) -> None:
    assert main(["--root", str(repo), "lock", "does_not_exist"]) == EXIT_ERROR


def test_locking_empty_directory_is_an_error(repo: Path) -> None:
    (repo / "empty").mkdir()
    assert main(["--root", str(repo), "lock", "empty"]) == EXIT_ERROR


@pytest.mark.parametrize(
    "payload",
    [
        [],
        {"version": 1},
        {"version": 1, "files": []},
        {"version": 1, "files": {"tests/test_a.py": 123}},
    ],
)
def test_structurally_invalid_lockfile_is_an_error(repo: Path, payload: object) -> None:
    path = repo / lockfile.LOCK_PATH
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps(payload))
    assert verify(repo) == EXIT_ERROR
