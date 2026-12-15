"""Stage 5: a reviewer agent reviews the diff against the spec.

Guarantees enforced here, outside the agent:
- the spec file exists and is non-empty;
- the diff is non-empty (there must be something to review);
- the reviewer agent runs to completion;
- the findings are written to a review evidence file.
"""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path

from astack.agents import DEFAULT_TIMEOUT_SECONDS, run_agent
from astack.config import Config
from astack.errors import AstackError

EVIDENCE_DIR = ".astack"
EVIDENCE_FILE = "review.md"

PROMPT_TEMPLATE = """\
You are the reviewer in a quality-gated development pipeline.
Review the diff below against the specification. Check for:
- Correctness: does the diff implement what the spec requires?
- Missing acceptance criteria: are any spec requirements unaddressed?
- Security issues: injection, hardcoded secrets, unsafe deserialization, etc.
- Code quality: naming, duplication, error handling, test coverage.

Output your findings as structured Markdown with sections for each category.
If everything looks good, say so explicitly and explain why.

Specification ({spec_name}):
---
{spec}
---

Diff to review:
---
{diff}
---
"""


class ReviewError(AstackError):
    """Raised when the review stage's guarantees are not met."""


@dataclass(frozen=True)
class ReviewResult:
    agent: str
    findings: str
    output_path: Path


def _read_spec(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def _get_diff(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["git", "diff", f"{base}...HEAD"],  # noqa: S607
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def build_prompt(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=spec, diff=diff)


def _write_evidence(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def review(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(spec_path, diff)
    name, command = config.command_for("reviewer")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)
