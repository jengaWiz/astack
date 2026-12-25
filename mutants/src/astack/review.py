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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class ReviewError(AstackError):
    """Raised when the review stage's guarantees are not met."""


@dataclass(frozen=True)
class ReviewResult:
    agent: str
    findings: str
    output_path: Path
mutants_x__read_spec__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__read_spec__mutmut)
def _read_spec(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def x__read_spec__mutmut_orig(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def x__read_spec__mutmut_1(spec_path: Path) -> str:
    try:
        spec = None
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def x__read_spec__mutmut_2(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding=None)
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def x__read_spec__mutmut_3(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="XXutf-8XX")
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def x__read_spec__mutmut_4(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="UTF-8")
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def x__read_spec__mutmut_5(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ReviewError(None) from exc
    if not spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def x__read_spec__mutmut_6(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if spec.strip():
        raise ReviewError(f"spec is empty: {spec_path}")
    return spec


def x__read_spec__mutmut_7(spec_path: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ReviewError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise ReviewError(None)
    return spec

mutants_x__read_spec__mutmut['_mutmut_orig'] = x__read_spec__mutmut_orig # type: ignore # mutmut generated
mutants_x__read_spec__mutmut['x__read_spec__mutmut_1'] = x__read_spec__mutmut_1 # type: ignore # mutmut generated
mutants_x__read_spec__mutmut['x__read_spec__mutmut_2'] = x__read_spec__mutmut_2 # type: ignore # mutmut generated
mutants_x__read_spec__mutmut['x__read_spec__mutmut_3'] = x__read_spec__mutmut_3 # type: ignore # mutmut generated
mutants_x__read_spec__mutmut['x__read_spec__mutmut_4'] = x__read_spec__mutmut_4 # type: ignore # mutmut generated
mutants_x__read_spec__mutmut['x__read_spec__mutmut_5'] = x__read_spec__mutmut_5 # type: ignore # mutmut generated
mutants_x__read_spec__mutmut['x__read_spec__mutmut_6'] = x__read_spec__mutmut_6 # type: ignore # mutmut generated
mutants_x__read_spec__mutmut['x__read_spec__mutmut_7'] = x__read_spec__mutmut_7 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__get_diff__mutmut)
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


def x__get_diff__mutmut_orig(root: Path, diff_file: Path | None, base: str) -> str:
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


def x__get_diff__mutmut_1(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is None:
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


def x__get_diff__mutmut_2(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = None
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


def x__get_diff__mutmut_3(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding=None)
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


def x__get_diff__mutmut_4(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="XXutf-8XX")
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


def x__get_diff__mutmut_5(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="UTF-8")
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


def x__get_diff__mutmut_6(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(None) from exc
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


def x__get_diff__mutmut_7(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = None
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_8(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            None,  # noqa: S607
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


def x__get_diff__mutmut_9(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["git", "diff", f"{base}...HEAD"],  # noqa: S607
            cwd=None,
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


def x__get_diff__mutmut_10(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["git", "diff", f"{base}...HEAD"],  # noqa: S607
            cwd=root,
            capture_output=None,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_11(root: Path, diff_file: Path | None, base: str) -> str:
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
            text=None,
            check=False,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_12(root: Path, diff_file: Path | None, base: str) -> str:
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
            check=None,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_13(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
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


def x__get_diff__mutmut_14(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["git", "diff", f"{base}...HEAD"],  # noqa: S607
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


def x__get_diff__mutmut_15(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["git", "diff", f"{base}...HEAD"],  # noqa: S607
            cwd=root,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_16(root: Path, diff_file: Path | None, base: str) -> str:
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
            check=False,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_17(root: Path, diff_file: Path | None, base: str) -> str:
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
            )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_18(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["XXgitXX", "diff", f"{base}...HEAD"],  # noqa: S607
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


def x__get_diff__mutmut_19(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["GIT", "diff", f"{base}...HEAD"],  # noqa: S607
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


def x__get_diff__mutmut_20(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["git", "XXdiffXX", f"{base}...HEAD"],  # noqa: S607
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


def x__get_diff__mutmut_21(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["git", "DIFF", f"{base}...HEAD"],  # noqa: S607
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


def x__get_diff__mutmut_22(root: Path, diff_file: Path | None, base: str) -> str:
    if diff_file is not None:
        try:
            diff = diff_file.read_text(encoding="utf-8")
        except OSError as exc:
            raise ReviewError(f"cannot read diff file {diff_file}: {exc}") from exc
    else:
        proc = subprocess.run(  # noqa: S603  # nosemgrep
            ["git", "diff", f"{base}...HEAD"],  # noqa: S607
            cwd=root,
            capture_output=False,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_23(root: Path, diff_file: Path | None, base: str) -> str:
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
            text=False,
            check=False,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_24(root: Path, diff_file: Path | None, base: str) -> str:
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
            check=True,
        )
        if proc.returncode != 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_25(root: Path, diff_file: Path | None, base: str) -> str:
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
        if proc.returncode == 0:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_26(root: Path, diff_file: Path | None, base: str) -> str:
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
        if proc.returncode != 1:
            raise ReviewError(f"git diff failed: {proc.stderr.strip()}")
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_27(root: Path, diff_file: Path | None, base: str) -> str:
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
            raise ReviewError(None)
        diff = proc.stdout
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_28(root: Path, diff_file: Path | None, base: str) -> str:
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
        diff = None
    if not diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_29(root: Path, diff_file: Path | None, base: str) -> str:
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
    if diff.strip():
        raise ReviewError("diff is empty: nothing to review")
    return diff


def x__get_diff__mutmut_30(root: Path, diff_file: Path | None, base: str) -> str:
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
        raise ReviewError(None)
    return diff


def x__get_diff__mutmut_31(root: Path, diff_file: Path | None, base: str) -> str:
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
        raise ReviewError("XXdiff is empty: nothing to reviewXX")
    return diff


def x__get_diff__mutmut_32(root: Path, diff_file: Path | None, base: str) -> str:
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
        raise ReviewError("DIFF IS EMPTY: NOTHING TO REVIEW")
    return diff

mutants_x__get_diff__mutmut['_mutmut_orig'] = x__get_diff__mutmut_orig # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_1'] = x__get_diff__mutmut_1 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_2'] = x__get_diff__mutmut_2 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_3'] = x__get_diff__mutmut_3 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_4'] = x__get_diff__mutmut_4 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_5'] = x__get_diff__mutmut_5 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_6'] = x__get_diff__mutmut_6 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_7'] = x__get_diff__mutmut_7 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_8'] = x__get_diff__mutmut_8 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_9'] = x__get_diff__mutmut_9 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_10'] = x__get_diff__mutmut_10 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_11'] = x__get_diff__mutmut_11 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_12'] = x__get_diff__mutmut_12 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_13'] = x__get_diff__mutmut_13 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_14'] = x__get_diff__mutmut_14 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_15'] = x__get_diff__mutmut_15 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_16'] = x__get_diff__mutmut_16 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_17'] = x__get_diff__mutmut_17 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_18'] = x__get_diff__mutmut_18 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_19'] = x__get_diff__mutmut_19 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_20'] = x__get_diff__mutmut_20 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_21'] = x__get_diff__mutmut_21 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_22'] = x__get_diff__mutmut_22 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_23'] = x__get_diff__mutmut_23 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_24'] = x__get_diff__mutmut_24 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_25'] = x__get_diff__mutmut_25 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_26'] = x__get_diff__mutmut_26 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_27'] = x__get_diff__mutmut_27 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_28'] = x__get_diff__mutmut_28 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_29'] = x__get_diff__mutmut_29 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_30'] = x__get_diff__mutmut_30 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_31'] = x__get_diff__mutmut_31 # type: ignore # mutmut generated
mutants_x__get_diff__mutmut['x__get_diff__mutmut_32'] = x__get_diff__mutmut_32 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_prompt__mutmut)
def build_prompt(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=spec, diff=diff)


def x_build_prompt__mutmut_orig(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=spec, diff=diff)


def x_build_prompt__mutmut_1(spec_path: Path, diff: str) -> str:
    spec = None
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=spec, diff=diff)


def x_build_prompt__mutmut_2(spec_path: Path, diff: str) -> str:
    spec = _read_spec(None)
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=spec, diff=diff)


def x_build_prompt__mutmut_3(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec_name=None, spec=spec, diff=diff)


def x_build_prompt__mutmut_4(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=None, diff=diff)


def x_build_prompt__mutmut_5(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=spec, diff=None)


def x_build_prompt__mutmut_6(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec=spec, diff=diff)


def x_build_prompt__mutmut_7(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, diff=diff)


def x_build_prompt__mutmut_8(spec_path: Path, diff: str) -> str:
    spec = _read_spec(spec_path)
    return PROMPT_TEMPLATE.format(spec_name=spec_path.name, spec=spec, )

mutants_x_build_prompt__mutmut['_mutmut_orig'] = x_build_prompt__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_1'] = x_build_prompt__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_2'] = x_build_prompt__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_3'] = x_build_prompt__mutmut_3 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_4'] = x_build_prompt__mutmut_4 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_5'] = x_build_prompt__mutmut_5 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_6'] = x_build_prompt__mutmut_6 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_7'] = x_build_prompt__mutmut_7 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_8'] = x_build_prompt__mutmut_8 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__write_evidence__mutmut)
def _write_evidence(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_orig(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_1(root: Path, findings: str) -> Path:
    evidence_dir = None
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_2(root: Path, findings: str) -> Path:
    evidence_dir = root * EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_3(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=None, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_4(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=None)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_5(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_6(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, )
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_7(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=False, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_8(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=False)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_9(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = None
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_10(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir * EVIDENCE_FILE
    output_path.write_text(findings, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_11(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(None, encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_12(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding=None)
    return output_path


def x__write_evidence__mutmut_13(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(encoding="utf-8")
    return output_path


def x__write_evidence__mutmut_14(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, )
    return output_path


def x__write_evidence__mutmut_15(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="XXutf-8XX")
    return output_path


def x__write_evidence__mutmut_16(root: Path, findings: str) -> Path:
    evidence_dir = root / EVIDENCE_DIR
    evidence_dir.mkdir(parents=True, exist_ok=True)
    output_path = evidence_dir / EVIDENCE_FILE
    output_path.write_text(findings, encoding="UTF-8")
    return output_path

mutants_x__write_evidence__mutmut['_mutmut_orig'] = x__write_evidence__mutmut_orig # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_1'] = x__write_evidence__mutmut_1 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_2'] = x__write_evidence__mutmut_2 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_3'] = x__write_evidence__mutmut_3 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_4'] = x__write_evidence__mutmut_4 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_5'] = x__write_evidence__mutmut_5 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_6'] = x__write_evidence__mutmut_6 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_7'] = x__write_evidence__mutmut_7 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_8'] = x__write_evidence__mutmut_8 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_9'] = x__write_evidence__mutmut_9 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_10'] = x__write_evidence__mutmut_10 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_11'] = x__write_evidence__mutmut_11 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_12'] = x__write_evidence__mutmut_12 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_13'] = x__write_evidence__mutmut_13 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_14'] = x__write_evidence__mutmut_14 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_15'] = x__write_evidence__mutmut_15 # type: ignore # mutmut generated
mutants_x__write_evidence__mutmut['x__write_evidence__mutmut_16'] = x__write_evidence__mutmut_16 # type: ignore # mutmut generated
mutants_x_review__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_review__mutmut)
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


def x_review__mutmut_orig(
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


def x_review__mutmut_1(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "XXmainXX",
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


def x_review__mutmut_2(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "MAIN",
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


def x_review__mutmut_3(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = None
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


def x_review__mutmut_4(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(None, diff_file, base)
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


def x_review__mutmut_5(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, None, base)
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


def x_review__mutmut_6(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, None)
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


def x_review__mutmut_7(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(diff_file, base)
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


def x_review__mutmut_8(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, base)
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


def x_review__mutmut_9(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, )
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


def x_review__mutmut_10(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = None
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


def x_review__mutmut_11(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(None, diff)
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


def x_review__mutmut_12(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(spec_path, None)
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


def x_review__mutmut_13(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(diff)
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


def x_review__mutmut_14(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(spec_path, )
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


def x_review__mutmut_15(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(spec_path, diff)
    name, command = None
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_16(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(spec_path, diff)
    name, command = config.command_for(None)
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_17(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(spec_path, diff)
    name, command = config.command_for("XXreviewerXX")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_18(
    spec_path: Path,
    root: Path,
    config: Config,
    diff_file: Path | None = None,
    base: str = "main",
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> ReviewResult:
    diff = _get_diff(root, diff_file, base)
    prompt = build_prompt(spec_path, diff)
    name, command = config.command_for("REVIEWER")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_19(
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
    result = None
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_20(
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
    result = run_agent(None, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_21(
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
    result = run_agent(name, None, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_22(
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
    result = run_agent(name, command, None, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_23(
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
    result = run_agent(name, command, prompt, None, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_24(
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
    result = run_agent(name, command, prompt, root, None)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_25(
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
    result = run_agent(command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_26(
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
    result = run_agent(name, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_27(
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
    result = run_agent(name, command, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_28(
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
    result = run_agent(name, command, prompt, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_29(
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
    result = run_agent(name, command, prompt, root, )
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_30(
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
    if result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_31(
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
        detail = None
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_32(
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
        detail = result.stderr.strip()[-500:] and "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_33(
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
        detail = result.stderr.strip()[+500:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_34(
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
        detail = result.stderr.strip()[-501:] or "no error output"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_35(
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
        detail = result.stderr.strip()[-500:] or "XXno error outputXX"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_36(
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
        detail = result.stderr.strip()[-500:] or "NO ERROR OUTPUT"
        raise ReviewError(f"reviewer '{name}' exited {result.returncode}: {detail}")

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_37(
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
        raise ReviewError(None)

    findings = result.stdout.strip()
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_38(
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

    findings = None
    if not findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_39(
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
    if findings:
        findings = "(reviewer produced no output)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_40(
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
        findings = None
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_41(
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
        findings = "XX(reviewer produced no output)XX"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_42(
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
        findings = "(REVIEWER PRODUCED NO OUTPUT)"
    output_path = _write_evidence(root, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_43(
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
    output_path = None
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_44(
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
    output_path = _write_evidence(None, findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_45(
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
    output_path = _write_evidence(root, None)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_46(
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
    output_path = _write_evidence(findings)
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_47(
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
    output_path = _write_evidence(root, )
    return ReviewResult(agent=name, findings=findings, output_path=output_path)


def x_review__mutmut_48(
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
    return ReviewResult(agent=None, findings=findings, output_path=output_path)


def x_review__mutmut_49(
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
    return ReviewResult(agent=name, findings=None, output_path=output_path)


def x_review__mutmut_50(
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
    return ReviewResult(agent=name, findings=findings, output_path=None)


def x_review__mutmut_51(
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
    return ReviewResult(findings=findings, output_path=output_path)


def x_review__mutmut_52(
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
    return ReviewResult(agent=name, output_path=output_path)


def x_review__mutmut_53(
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
    return ReviewResult(agent=name, findings=findings, )

mutants_x_review__mutmut['_mutmut_orig'] = x_review__mutmut_orig # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_1'] = x_review__mutmut_1 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_2'] = x_review__mutmut_2 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_3'] = x_review__mutmut_3 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_4'] = x_review__mutmut_4 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_5'] = x_review__mutmut_5 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_6'] = x_review__mutmut_6 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_7'] = x_review__mutmut_7 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_8'] = x_review__mutmut_8 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_9'] = x_review__mutmut_9 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_10'] = x_review__mutmut_10 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_11'] = x_review__mutmut_11 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_12'] = x_review__mutmut_12 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_13'] = x_review__mutmut_13 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_14'] = x_review__mutmut_14 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_15'] = x_review__mutmut_15 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_16'] = x_review__mutmut_16 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_17'] = x_review__mutmut_17 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_18'] = x_review__mutmut_18 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_19'] = x_review__mutmut_19 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_20'] = x_review__mutmut_20 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_21'] = x_review__mutmut_21 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_22'] = x_review__mutmut_22 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_23'] = x_review__mutmut_23 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_24'] = x_review__mutmut_24 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_25'] = x_review__mutmut_25 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_26'] = x_review__mutmut_26 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_27'] = x_review__mutmut_27 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_28'] = x_review__mutmut_28 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_29'] = x_review__mutmut_29 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_30'] = x_review__mutmut_30 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_31'] = x_review__mutmut_31 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_32'] = x_review__mutmut_32 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_33'] = x_review__mutmut_33 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_34'] = x_review__mutmut_34 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_35'] = x_review__mutmut_35 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_36'] = x_review__mutmut_36 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_37'] = x_review__mutmut_37 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_38'] = x_review__mutmut_38 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_39'] = x_review__mutmut_39 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_40'] = x_review__mutmut_40 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_41'] = x_review__mutmut_41 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_42'] = x_review__mutmut_42 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_43'] = x_review__mutmut_43 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_44'] = x_review__mutmut_44 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_45'] = x_review__mutmut_45 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_46'] = x_review__mutmut_46 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_47'] = x_review__mutmut_47 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_48'] = x_review__mutmut_48 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_49'] = x_review__mutmut_49 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_50'] = x_review__mutmut_50 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_51'] = x_review__mutmut_51 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_52'] = x_review__mutmut_52 # type: ignore # mutmut generated
mutants_x_review__mutmut['x_review__mutmut_53'] = x_review__mutmut_53 # type: ignore # mutmut generated
