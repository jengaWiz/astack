from __future__ import annotations

import json
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from astack.cli import EXIT_ERROR, EXIT_OK, main
from astack.config import CONFIG_FILE, load_config
from astack.review import EVIDENCE_DIR, EVIDENCE_FILE, ReviewError, build_prompt, review

SPEC = "# Add\n\nAcceptance criteria:\n- add(2, 3) returns 5\n"
DIFF = """\
diff --git a/calc.py b/calc.py
--- a/calc.py
+++ b/calc.py
@@ -0,0 +1,2 @@
+def add(a, b):
+    return a + b
"""


def git(root: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


@pytest.fixture()
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    (root / "spec.md").write_text(SPEC)
    (root / "calc.py").write_text("")
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "init")
    return root


def use_agent(repo: Path, body: str) -> None:
    """Install a fake reviewer agent that writes its stdout from a Python script."""
    script = repo.parent / "agent.py"
    script.write_text(textwrap.dedent(body))
    command = json.dumps([sys.executable, str(script), "{prompt}"])
    config_text = f'[agents.fake]\ncommand = {command}\n[roles]\nreviewer = "fake"\n'
    (repo / CONFIG_FILE).write_text(config_text)
    git(repo, "add", CONFIG_FILE)
    git(repo, "commit", "-q", "-m", "config")


def reviewer_script(output: str) -> str:
    """Return a script body that prints the given output to stdout."""
    return f"""\
import sys
print({output!r})
"""


def run_review(repo: Path, diff_file: Path | None = None, base: str = "main") -> str:
    result = review(repo / "spec.md", repo, load_config(repo), diff_file, base, timeout=60)
    return result.findings


# --- Happy path ---


def test_review_with_diff_file(repo: Path, tmp_path: Path) -> None:
    findings_text = "## Correctness\nAll good."
    use_agent(repo, reviewer_script(findings_text))
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    findings = run_review(repo, diff_file=diff_path)
    assert "All good" in findings
    evidence = repo / EVIDENCE_DIR / EVIDENCE_FILE
    assert evidence.exists()
    assert "All good" in evidence.read_text()


def test_review_writes_evidence_file(repo: Path, tmp_path: Path) -> None:
    use_agent(repo, reviewer_script("Looks fine."))
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    result = review(repo / "spec.md", repo, load_config(repo), diff_path, timeout=60)
    assert result.output_path == repo / EVIDENCE_DIR / EVIDENCE_FILE
    assert result.output_path.read_text() == "Looks fine."


def test_review_returns_agent_name(repo: Path, tmp_path: Path) -> None:
    use_agent(repo, reviewer_script("ok"))
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    result = review(repo / "spec.md", repo, load_config(repo), diff_path, timeout=60)
    assert result.agent == "fake"


# --- Prompt checks ---


def test_prompt_contains_spec_and_diff(repo: Path, tmp_path: Path) -> None:
    capture = tmp_path / "prompt.txt"
    body = f"""\
import sys
from pathlib import Path
Path({str(capture)!r}).write_text(sys.argv[1])
print("findings")
"""
    use_agent(repo, body)
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    run_review(repo, diff_file=diff_path)
    prompt = capture.read_text()
    assert "add(2, 3) returns 5" in prompt
    assert "def add(a, b):" in prompt
    assert "Security issues" in prompt


# --- Error paths ---


def test_empty_diff_file_rejected(repo: Path, tmp_path: Path) -> None:
    use_agent(repo, reviewer_script("ok"))
    diff_path = tmp_path / "empty.diff"
    diff_path.write_text("   \n")
    with pytest.raises(ReviewError, match="diff is empty"):
        run_review(repo, diff_file=diff_path)


def test_missing_diff_file_rejected(repo: Path, tmp_path: Path) -> None:
    use_agent(repo, reviewer_script("ok"))
    with pytest.raises(ReviewError, match="cannot read diff file"):
        run_review(repo, diff_file=tmp_path / "nope.diff")


def test_empty_spec_rejected(repo: Path, tmp_path: Path) -> None:
    use_agent(repo, reviewer_script("ok"))
    empty_spec = repo / "empty.md"
    empty_spec.write_text("   \n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "empty spec")
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    with pytest.raises(ReviewError, match="spec is empty"):
        review(empty_spec, repo, load_config(repo), diff_path, timeout=60)


def test_missing_spec_rejected(repo: Path, tmp_path: Path) -> None:
    use_agent(repo, reviewer_script("ok"))
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    with pytest.raises(ReviewError, match="cannot read spec"):
        review(repo / "nope.md", repo, load_config(repo), diff_path, timeout=60)


def test_agent_failure_reported(repo: Path, tmp_path: Path) -> None:
    use_agent(repo, "import sys\nsys.stderr.write('boom')\nsys.exit(4)\n")
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    with pytest.raises(ReviewError, match="exited 4: boom"):
        run_review(repo, diff_file=diff_path)


def test_empty_git_diff_rejected(repo: Path) -> None:
    """When no --diff-file and git diff is empty, raise an error."""
    use_agent(repo, reviewer_script("ok"))
    # HEAD is on main with no changes, so git diff main...HEAD is empty.
    with pytest.raises(ReviewError, match="diff is empty"):
        run_review(repo, base="HEAD")


def test_agent_empty_output_handled(repo: Path, tmp_path: Path) -> None:
    """If the agent writes nothing to stdout, the findings note that."""
    use_agent(repo, "pass\n")
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    result = review(repo / "spec.md", repo, load_config(repo), diff_path, timeout=60)
    assert "no output" in result.findings


# --- build_prompt unit test ---


def test_build_prompt_includes_sections(tmp_path: Path) -> None:
    spec_path = tmp_path / "spec.md"
    spec_path.write_text(SPEC)
    prompt = build_prompt(spec_path, DIFF)
    assert "add(2, 3) returns 5" in prompt
    assert "def add(a, b):" in prompt
    assert "Correctness" in prompt


# --- CLI integration ---


def test_cli_review(repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    use_agent(repo, reviewer_script("All clear."))
    diff_path = tmp_path / "test.diff"
    diff_path.write_text(DIFF)
    code = main(
        [
            "--root",
            str(repo),
            "review",
            str(repo / "spec.md"),
            "--diff-file",
            str(diff_path),
            "--timeout",
            "60",
        ]
    )
    assert code == EXIT_OK
    out = capsys.readouterr().out
    assert "review.md" in out


def test_cli_reports_review_errors(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    use_agent(repo, reviewer_script("ok"))
    diff_path = tmp_path / "empty.diff"
    diff_path.write_text("   \n")
    code = main(
        [
            "--root",
            str(repo),
            "review",
            str(repo / "spec.md"),
            "--diff-file",
            str(diff_path),
            "--timeout",
            "60",
        ]
    )
    assert code == EXIT_ERROR
    assert "diff is empty" in capsys.readouterr().err
