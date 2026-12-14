from __future__ import annotations

import json
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from astack import lockfile
from astack.cli import EXIT_ERROR, EXIT_OK, main
from astack.config import CONFIG_FILE, load_config
from astack.write_tests import StageError, working_tree_changes, write_tests

SPEC = "# Add\n\nAcceptance criteria:\n- add(2, 3) returns 5\n"

FAILING_TEST = "from calc import add\n\ndef test_add():\n    assert add(2, 3) == 5\n"
PASSING_TEST = "def test_trivial():\n    assert True\n"


def git(root: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    (root / "tests").mkdir(parents=True)
    (root / "calc.py").write_text("")
    (root / "spec.md").write_text(SPEC)
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "init")
    return root


def use_agent(repo: Path, body: str) -> None:
    """Install a fake test-writer agent: a Python script run with the prompt as argv[1]."""
    script = repo.parent / "agent.py"
    script.write_text(textwrap.dedent(body))
    command = json.dumps([sys.executable, str(script), "{prompt}"])
    config_text = f'[agents.fake]\ncommand = {command}\n[roles]\ntest_writer = "fake"\n'
    (repo / CONFIG_FILE).write_text(config_text)
    git(repo, "add", CONFIG_FILE)
    git(repo, "commit", "-q", "-m", "config")


def writer(path: str, content: str) -> str:
    return f"""
        from pathlib import Path
        Path({path!r}).parent.mkdir(parents=True, exist_ok=True)
        Path({path!r}).write_text({content!r})
    """


def run_stage(repo: Path) -> list[str]:
    return write_tests(repo / "spec.md", repo, load_config(repo), timeout=60).new_tests


def test_failing_tests_are_added_and_locked(repo: Path) -> None:
    use_agent(repo, writer("tests/test_add.py", FAILING_TEST))
    assert run_stage(repo) == ["tests/test_add.py"]
    assert "tests/test_add.py" in lockfile.read_lock(repo)
    assert lockfile.verify(repo).ok


def test_existing_lock_entries_are_kept(repo: Path) -> None:
    (repo / "tests" / "test_old.py").write_text(PASSING_TEST)
    lockfile.add_to_lock([repo / "tests" / "test_old.py"], repo)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "old")
    use_agent(repo, writer("tests/test_add.py", FAILING_TEST))
    run_stage(repo)
    assert set(lockfile.read_lock(repo)) == {"tests/test_old.py", "tests/test_add.py"}


def test_prompt_contains_spec_and_rules(repo: Path) -> None:
    capture = repo.parent / "prompt.txt"
    body = (
        writer("tests/test_add.py", FAILING_TEST)
        + f"""
        import sys
        Path({str(capture)!r}).write_text(sys.argv[1])
    """
    )
    use_agent(repo, body)
    run_stage(repo)
    prompt = capture.read_text()
    assert "add(2, 3) returns 5" in prompt
    assert "Do not write implementation code" in prompt


def test_tests_that_already_pass_are_rejected(repo: Path) -> None:
    use_agent(repo, writer("tests/test_add.py", PASSING_TEST))
    with pytest.raises(StageError, match="already pass"):
        run_stage(repo)


def test_editing_implementation_is_rejected(repo: Path) -> None:
    body = writer("tests/test_add.py", FAILING_TEST) + writer("calc.py", "def add(a, b): ...")
    use_agent(repo, body)
    with pytest.raises(StageError, match=r"modified or deleted existing files: calc\.py"):
        run_stage(repo)


def test_new_file_outside_tests_is_rejected(repo: Path) -> None:
    body = writer("tests/test_add.py", FAILING_TEST) + writer("helper.py", "x = 1\n")
    use_agent(repo, body)
    with pytest.raises(StageError, match=r"outside the rules: helper\.py"):
        run_stage(repo)


def test_non_test_file_in_tests_dir_is_rejected(repo: Path) -> None:
    use_agent(repo, writer("tests/utils.py", "x = 1\n"))
    with pytest.raises(StageError, match=r"outside the rules: tests/utils\.py"):
        run_stage(repo)


def test_no_tests_is_rejected(repo: Path) -> None:
    use_agent(repo, "pass\n")
    with pytest.raises(StageError, match="did not add any test files"):
        run_stage(repo)


def test_agent_failure_is_reported(repo: Path) -> None:
    use_agent(repo, "import sys\nsys.stderr.write('boom')\nsys.exit(4)\n")
    with pytest.raises(StageError, match="exited 4: boom"):
        run_stage(repo)


def test_dirty_tree_is_rejected(repo: Path) -> None:
    use_agent(repo, writer("tests/test_add.py", FAILING_TEST))
    (repo / "scratch.txt").write_text("uncommitted")
    with pytest.raises(StageError, match="must be clean"):
        run_stage(repo)


def test_empty_spec_is_rejected(repo: Path) -> None:
    use_agent(repo, writer("tests/test_add.py", FAILING_TEST))
    (repo / "empty.md").write_text("   \n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "empty spec")
    with pytest.raises(StageError, match="spec is empty"):
        write_tests(repo / "empty.md", repo, load_config(repo), timeout=60)


def test_missing_spec_is_rejected(repo: Path) -> None:
    use_agent(repo, writer("tests/test_add.py", FAILING_TEST))
    with pytest.raises(StageError, match="cannot read spec"):
        write_tests(repo / "nope.md", repo, load_config(repo), timeout=60)


def test_not_a_git_repo_is_rejected(tmp_path: Path) -> None:
    with pytest.raises(StageError, match="not a git repository"):
        working_tree_changes(tmp_path)


def test_rename_is_reported_as_a_change(repo: Path) -> None:
    git(repo, "mv", "calc.py", "calc2.py")
    _, changed = working_tree_changes(repo)
    assert "calc2.py" in changed
    assert "calc.py" not in changed


def test_cli_write_tests(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    use_agent(repo, writer("tests/test_add.py", FAILING_TEST))
    code = main(["--root", str(repo), "write-tests", str(repo / "spec.md"), "--timeout", "60"])
    assert code == EXIT_OK
    assert "tests/test_add.py" in capsys.readouterr().out


def test_cli_reports_stage_errors(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    use_agent(repo, writer("tests/test_add.py", PASSING_TEST))
    code = main(["--root", str(repo), "write-tests", str(repo / "spec.md"), "--timeout", "60"])
    assert code == EXIT_ERROR
    assert "already pass" in capsys.readouterr().err
