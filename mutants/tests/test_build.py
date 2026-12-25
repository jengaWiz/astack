from __future__ import annotations

import json
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from astack import lockfile
from astack.build import BuildError, BuildResult, build, build_prompt
from astack.cli import EXIT_ERROR, EXIT_OK, main
from astack.config import CONFIG_FILE, load_config

SPEC = "# Add\n\nAcceptance criteria:\n- add(2, 3) returns 5\n"

LOCKED_TEST = "from calc import add\n\ndef test_add():\n    assert add(2, 3) == 5\n"

IMPLEMENTATION = "def add(a, b):\n    return a + b\n"


def git(root: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Set up a repo with a spec, a locked failing test, and a clean tree."""
    root = tmp_path / "repo"
    (root / "tests").mkdir(parents=True)
    (root / "calc.py").write_text("")
    (root / "spec.md").write_text(SPEC)

    # Write the locked test
    (root / "tests" / "test_add.py").write_text(LOCKED_TEST)

    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "init")

    # Create the lockfile
    lockfile.add_to_lock([root / "tests" / "test_add.py"], root)
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "lock")

    return root


def use_agent(repo: Path, body: str) -> None:
    """Install a fake builder agent."""
    script = repo.parent / "agent.py"
    script.write_text(textwrap.dedent(body))
    command = json.dumps([sys.executable, str(script), "{prompt}"])
    config_text = (
        f"[agents.fake]\ncommand = {command}\n"
        '[roles]\ntest_writer = "codex"\nbuilder = "fake"\nreviewer = "codex"\n'
    )
    (repo / CONFIG_FILE).write_text(config_text)
    git(repo, "add", CONFIG_FILE)
    git(repo, "commit", "-q", "-m", "config")


def impl_writer(path: str, content: str) -> str:
    return f"""
        from pathlib import Path
        Path({path!r}).parent.mkdir(parents=True, exist_ok=True)
        Path({path!r}).write_text({content!r})
    """


def run_stage(repo: Path) -> BuildResult:
    return build(repo / "spec.md", repo, load_config(repo), timeout=60)


# --- Happy path ---


def test_build_succeeds_when_tests_pass(repo: Path) -> None:
    use_agent(repo, impl_writer("calc.py", IMPLEMENTATION))
    result = run_stage(repo)
    assert result.agent == "fake"
    assert "calc.py" in result.files_changed
    assert result.tests_passed > 0


def test_prompt_contains_spec_and_test_contents(repo: Path) -> None:
    prompt = build_prompt(repo / "spec.md", repo)
    assert "add(2, 3) returns 5" in prompt
    assert "def test_add():" in prompt
    assert "Do NOT edit" in prompt


# --- Pre-condition checks ---


def test_dirty_tree_is_rejected(repo: Path) -> None:
    use_agent(repo, impl_writer("calc.py", IMPLEMENTATION))
    (repo / "scratch.txt").write_text("uncommitted")
    with pytest.raises(BuildError, match="must be clean"):
        run_stage(repo)


def test_modified_lock_before_build_is_rejected(repo: Path) -> None:
    use_agent(repo, impl_writer("calc.py", IMPLEMENTATION))
    # Tamper with a locked test before running
    (repo / "tests" / "test_add.py").write_text("# tampered\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "tamper")
    with pytest.raises(BuildError, match="already modified or missing"):
        run_stage(repo)


def test_empty_spec_is_rejected(repo: Path) -> None:
    (repo / "empty.md").write_text("   \n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "empty")
    with pytest.raises(BuildError, match="spec is empty"):
        build(repo / "empty.md", repo, load_config(repo), timeout=60)


def test_missing_spec_is_rejected(repo: Path) -> None:
    with pytest.raises(BuildError, match="cannot read spec"):
        build(repo / "nope.md", repo, load_config(repo), timeout=60)


# --- Post-condition checks ---


def test_agent_modifying_locked_tests_is_rejected(repo: Path) -> None:
    body = impl_writer("calc.py", IMPLEMENTATION) + impl_writer(
        "tests/test_add.py", "# rewritten\n"
    )
    use_agent(repo, body)
    with pytest.raises(BuildError, match="modified locked test files"):
        run_stage(repo)


def test_agent_deleting_locked_tests_is_rejected(repo: Path) -> None:
    body = (
        impl_writer("calc.py", IMPLEMENTATION)
        + """
        import os
        os.remove("tests/test_add.py")
    """
    )
    use_agent(repo, body)
    with pytest.raises(BuildError, match="modified locked test files"):
        run_stage(repo)


def test_tests_failing_after_build_is_rejected(repo: Path) -> None:
    # Write implementation that does NOT make tests pass
    use_agent(repo, impl_writer("calc.py", "def add(a, b):\n    return 0\n"))
    with pytest.raises(BuildError, match="did not all pass"):
        run_stage(repo)


def test_agent_failure_is_reported(repo: Path) -> None:
    use_agent(repo, "import sys\nsys.stderr.write('boom')\nsys.exit(4)\n")
    with pytest.raises(BuildError, match="exited 4: boom"):
        run_stage(repo)


# --- CLI integration ---


def test_cli_build(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    use_agent(repo, impl_writer("calc.py", IMPLEMENTATION))
    code = main(["--root", str(repo), "build", str(repo / "spec.md"), "--timeout", "60"])
    assert code == EXIT_OK
    out = capsys.readouterr().out
    assert "finished" in out.lower() or "Builder" in out


def test_cli_build_reports_errors(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    use_agent(repo, "import sys\nsys.exit(1)\n")
    code = main(["--root", str(repo), "build", str(repo / "spec.md"), "--timeout", "60"])
    assert code == EXIT_ERROR
    assert "astack:" in capsys.readouterr().err


# --- No locked tests ---


def test_no_lockfile_is_rejected(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    (root / "tests").mkdir(parents=True)
    (root / "spec.md").write_text(SPEC)
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "init")
    with pytest.raises(Exception, match="no lockfile"):
        build_prompt(root / "spec.md", root)
