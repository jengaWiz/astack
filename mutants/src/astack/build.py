"""Stage 3: the builder agent implements the feature so all locked tests pass.

Guarantees enforced here, outside the agent:
- the working tree is clean before the agent starts;
- locked tests are intact before and after the agent runs (astack verify);
- all locked tests pass after the agent finishes.
"""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from astack import lockfile
from astack.agents import DEFAULT_TIMEOUT_SECONDS, run_agent
from astack.config import Config
from astack.errors import AstackError
from astack.write_tests import working_tree_changes

PROMPT_TEMPLATE = """\
You are the builder in a quality-gated development pipeline.
Read the specification and the locked test files below, then implement the feature
so that every test passes.

Rules:
- Do NOT edit, delete, or rename any test file listed below.
- Implement the minimum code needed to make all tests pass.
- You may create new source files or edit existing ones (outside the test directory).
- Do not add any test files.

Specification ({spec_name}):
---
{spec}
---

Locked test files ({n_tests} file(s)):
{test_listing}
"""
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class BuildError(AstackError):
    """Raised when the build stage's guarantees are not met."""


@dataclass(frozen=True)
class BuildResult:
    agent: str
    files_changed: list[str]
    tests_passed: int
    tests_total: int
mutants_x__run__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__run__mutmut)
def _run(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=False
    )


def x__run__mutmut_orig(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=False
    )


def x__run__mutmut_1(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        None, cwd=root, capture_output=True, text=True, check=False
    )


def x__run__mutmut_2(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=None, capture_output=True, text=True, check=False
    )


def x__run__mutmut_3(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=None, text=True, check=False
    )


def x__run__mutmut_4(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=None, check=False
    )


def x__run__mutmut_5(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=None
    )


def x__run__mutmut_6(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        cwd=root, capture_output=True, text=True, check=False
    )


def x__run__mutmut_7(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, capture_output=True, text=True, check=False
    )


def x__run__mutmut_8(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, text=True, check=False
    )


def x__run__mutmut_9(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, check=False
    )


def x__run__mutmut_10(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, )


def x__run__mutmut_11(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=False, text=True, check=False
    )


def x__run__mutmut_12(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=False, check=False
    )


def x__run__mutmut_13(argv: list[str], root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603  # nosemgrep
        argv, cwd=root, capture_output=True, text=True, check=True
    )

mutants_x__run__mutmut['_mutmut_orig'] = x__run__mutmut_orig # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_1'] = x__run__mutmut_1 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_2'] = x__run__mutmut_2 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_3'] = x__run__mutmut_3 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_4'] = x__run__mutmut_4 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_5'] = x__run__mutmut_5 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_6'] = x__run__mutmut_6 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_7'] = x__run__mutmut_7 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_8'] = x__run__mutmut_8 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_9'] = x__run__mutmut_9 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_10'] = x__run__mutmut_10 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_11'] = x__run__mutmut_11 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_12'] = x__run__mutmut_12 # type: ignore # mutmut generated
mutants_x__run__mutmut['x__run__mutmut_13'] = x__run__mutmut_13 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__test_listing__mutmut)
def _test_listing(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_orig(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_1(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = None
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_2(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(None):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_3(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = None
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_4(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root * rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_5(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = None
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_6(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding=None)
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_7(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="XXutf-8XX")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_8(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="UTF-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(parts)


def x__test_listing__mutmut_9(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(None)
    return "\n".join(parts)


def x__test_listing__mutmut_10(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "\n".join(None)


def x__test_listing__mutmut_11(entries: dict[str, str], root: Path) -> str:
    """Build a text block showing each locked test file and its contents."""
    parts: list[str] = []
    for rel in sorted(entries):
        path = root / rel
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            parts.append(f"### {rel}\n```python\n{content}```\n")
    return "XX\nXX".join(parts)

mutants_x__test_listing__mutmut['_mutmut_orig'] = x__test_listing__mutmut_orig # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_1'] = x__test_listing__mutmut_1 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_2'] = x__test_listing__mutmut_2 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_3'] = x__test_listing__mutmut_3 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_4'] = x__test_listing__mutmut_4 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_5'] = x__test_listing__mutmut_5 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_6'] = x__test_listing__mutmut_6 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_7'] = x__test_listing__mutmut_7 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_8'] = x__test_listing__mutmut_8 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_9'] = x__test_listing__mutmut_9 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_10'] = x__test_listing__mutmut_10 # type: ignore # mutmut generated
mutants_x__test_listing__mutmut['x__test_listing__mutmut_11'] = x__test_listing__mutmut_11 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_prompt__mutmut)
def build_prompt(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_orig(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_1(spec_path: Path, root: Path) -> str:
    try:
        spec = None
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_2(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding=None)
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_3(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="XXutf-8XX")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_4(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="UTF-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_5(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(None) from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_6(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_7(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(None)

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_8(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = None
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_9(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(None)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_10(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_11(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError(None)

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_12(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("XXno locked tests found; run write-tests firstXX")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_13(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("NO LOCKED TESTS FOUND; RUN WRITE-TESTS FIRST")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_14(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = None
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_15(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(None, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_16(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, None)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_17(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_18(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, )
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_19(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=None,
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_20(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=None,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_21(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=None,
        test_listing=listing,
    )


def x_build_prompt__mutmut_22(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        test_listing=None,
    )


def x_build_prompt__mutmut_23(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec=spec,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_24(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        n_tests=len(entries),
        test_listing=listing,
    )


def x_build_prompt__mutmut_25(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        test_listing=listing,
    )


def x_build_prompt__mutmut_26(spec_path: Path, root: Path) -> str:
    try:
        spec = spec_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read spec {spec_path}: {exc}") from exc
    if not spec.strip():
        raise BuildError(f"spec is empty: {spec_path}")

    entries = lockfile.read_lock(root)
    if not entries:
        raise BuildError("no locked tests found; run write-tests first")

    listing = _test_listing(entries, root)
    return PROMPT_TEMPLATE.format(
        spec_name=spec_path.name,
        spec=spec,
        n_tests=len(entries),
        )

mutants_x_build_prompt__mutmut['_mutmut_orig'] = x_build_prompt__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_1'] = x_build_prompt__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_2'] = x_build_prompt__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_3'] = x_build_prompt__mutmut_3 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_4'] = x_build_prompt__mutmut_4 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_5'] = x_build_prompt__mutmut_5 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_6'] = x_build_prompt__mutmut_6 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_7'] = x_build_prompt__mutmut_7 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_8'] = x_build_prompt__mutmut_8 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_9'] = x_build_prompt__mutmut_9 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_10'] = x_build_prompt__mutmut_10 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_11'] = x_build_prompt__mutmut_11 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_12'] = x_build_prompt__mutmut_12 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_13'] = x_build_prompt__mutmut_13 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_14'] = x_build_prompt__mutmut_14 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_15'] = x_build_prompt__mutmut_15 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_16'] = x_build_prompt__mutmut_16 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_17'] = x_build_prompt__mutmut_17 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_18'] = x_build_prompt__mutmut_18 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_19'] = x_build_prompt__mutmut_19 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_20'] = x_build_prompt__mutmut_20 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_21'] = x_build_prompt__mutmut_21 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_22'] = x_build_prompt__mutmut_22 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_23'] = x_build_prompt__mutmut_23 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_24'] = x_build_prompt__mutmut_24 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_25'] = x_build_prompt__mutmut_25 # type: ignore # mutmut generated
mutants_x_build_prompt__mutmut['x_build_prompt__mutmut_26'] = x_build_prompt__mutmut_26 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse_pytest_summary__mutmut)
def _parse_pytest_summary(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_orig(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_1(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(None):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_2(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = None
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_3(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "XXpassedXX" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_4(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "PASSED" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_5(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" not in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_6(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = None
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_7(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(None):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_8(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" or i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_9(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(None) == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_10(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.lstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_11(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip("XX,XX") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_12(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") != "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_13(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "XXpassedXX" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_14(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "PASSED" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_15(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i >= 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_16(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 1:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_17(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = None
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_18(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(None)
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_19(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i + 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_20(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 2])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_21(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 1, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_22(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 1
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_23(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = None
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_24(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 1
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_25(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = None
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_26(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 1
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_27(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j <= len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_28(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total = int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_29(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total -= int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_30(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(None)
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_31(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j = 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_32(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j -= 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_33(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 3  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_34(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j = 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_35(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j -= 1
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_36(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 2
                    return passed, total
    return 0, 0


def x__parse_pytest_summary__mutmut_37(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 1, 0


def x__parse_pytest_summary__mutmut_38(output: str) -> tuple[int, int]:
    """Extract (passed, total) from pytest -q output. Return (0, 0) on parse failure."""
    for raw_line in reversed(output.strip().splitlines()):
        line = raw_line.strip()
        # e.g. "3 passed in 0.12s" or "2 passed, 1 failed in 0.5s"
        if "passed" in line:
            parts = line.split()
            for i, word in enumerate(parts):
                if word.rstrip(",") == "passed" and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except ValueError:
                        return 0, 0
                    # total = sum of all numeric counts before keywords
                    total = 0
                    j = 0
                    while j < len(parts):
                        try:
                            total += int(parts[j])
                            j += 2  # skip the keyword after the number
                        except ValueError:
                            j += 1
                    return passed, total
    return 0, 1

mutants_x__parse_pytest_summary__mutmut['_mutmut_orig'] = x__parse_pytest_summary__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_1'] = x__parse_pytest_summary__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_2'] = x__parse_pytest_summary__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_3'] = x__parse_pytest_summary__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_4'] = x__parse_pytest_summary__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_5'] = x__parse_pytest_summary__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_6'] = x__parse_pytest_summary__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_7'] = x__parse_pytest_summary__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_8'] = x__parse_pytest_summary__mutmut_8 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_9'] = x__parse_pytest_summary__mutmut_9 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_10'] = x__parse_pytest_summary__mutmut_10 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_11'] = x__parse_pytest_summary__mutmut_11 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_12'] = x__parse_pytest_summary__mutmut_12 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_13'] = x__parse_pytest_summary__mutmut_13 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_14'] = x__parse_pytest_summary__mutmut_14 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_15'] = x__parse_pytest_summary__mutmut_15 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_16'] = x__parse_pytest_summary__mutmut_16 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_17'] = x__parse_pytest_summary__mutmut_17 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_18'] = x__parse_pytest_summary__mutmut_18 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_19'] = x__parse_pytest_summary__mutmut_19 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_20'] = x__parse_pytest_summary__mutmut_20 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_21'] = x__parse_pytest_summary__mutmut_21 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_22'] = x__parse_pytest_summary__mutmut_22 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_23'] = x__parse_pytest_summary__mutmut_23 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_24'] = x__parse_pytest_summary__mutmut_24 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_25'] = x__parse_pytest_summary__mutmut_25 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_26'] = x__parse_pytest_summary__mutmut_26 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_27'] = x__parse_pytest_summary__mutmut_27 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_28'] = x__parse_pytest_summary__mutmut_28 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_29'] = x__parse_pytest_summary__mutmut_29 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_30'] = x__parse_pytest_summary__mutmut_30 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_31'] = x__parse_pytest_summary__mutmut_31 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_32'] = x__parse_pytest_summary__mutmut_32 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_33'] = x__parse_pytest_summary__mutmut_33 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_34'] = x__parse_pytest_summary__mutmut_34 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_35'] = x__parse_pytest_summary__mutmut_35 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_36'] = x__parse_pytest_summary__mutmut_36 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_37'] = x__parse_pytest_summary__mutmut_37 # type: ignore # mutmut generated
mutants_x__parse_pytest_summary__mutmut['x__parse_pytest_summary__mutmut_38'] = x__parse_pytest_summary__mutmut_38 # type: ignore # mutmut generated
mutants_x_build__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build__mutmut)
def build(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_orig(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_1(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = None
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_2(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(None)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_3(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked and changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_4(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError(None)

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_5(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("XXworking tree must be clean before the builder runsXX")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_6(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("WORKING TREE MUST BE CLEAN BEFORE THE BUILDER RUNS")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_7(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = None
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_8(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(None)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_9(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_10(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError(None)

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_11(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("XXlocked tests are already modified or missing; fix before buildingXX")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_12(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("LOCKED TESTS ARE ALREADY MODIFIED OR MISSING; FIX BEFORE BUILDING")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_13(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = None
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_14(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(None, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_15(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, None)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_16(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_17(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, )
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_18(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = None
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_19(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for(None)
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_20(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("XXbuilderXX")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_21(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("BUILDER")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_22(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = None
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_23(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(None, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_24(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, None, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_25(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, None, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_26(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, None, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_27(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, None)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_28(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_29(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_30(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_31(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_32(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, )
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_33(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_34(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = None
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_35(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] and "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_36(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[+500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_37(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-501:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_38(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "XXno error outputXX"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_39(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "NO ERROR OUTPUT"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_40(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(None)

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_41(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = None
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_42(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(None)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_43(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_44(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = None
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_45(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(None)
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_46(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(None)
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_47(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError(None)

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_48(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " - ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_49(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("XXbuilder modified locked test files: XX" + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_50(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("BUILDER MODIFIED LOCKED TEST FILES: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_51(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(None))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_52(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + "XX, XX".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_53(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = None
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_54(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(None)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_55(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = None
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_56(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(None)
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_57(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = None
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_58(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run(None, root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_59(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], None)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_60(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run(root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_61(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], )
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_62(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "XX-mXX", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_63(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-M", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_64(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "XXpytestXX", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_65(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "PYTEST", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_66(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "XX-qXX", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_67(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-Q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_68(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode == 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_69(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 1:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_70(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = None
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_71(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout - proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_72(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[+500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_73(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-501:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_74(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(None)

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_75(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = None

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_76(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(None)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_77(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = None
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_78(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(None)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_79(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = None

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_80(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(None)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_81(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after & changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_82(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=None,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_83(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=None,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_84(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=None,
        tests_total=total,
    )


def x_build__mutmut_85(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=None,
    )


def x_build__mutmut_86(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        files_changed=files_changed,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_87(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        tests_passed=passed,
        tests_total=total,
    )


def x_build__mutmut_88(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_total=total,
    )


def x_build__mutmut_89(
    spec_path: Path,
    root: Path,
    config: Config,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> BuildResult:
    # 1. Clean working tree
    untracked, changed = working_tree_changes(root)
    if untracked or changed:
        raise BuildError("working tree must be clean before the builder runs")

    # 2. Verify locked tests are intact before starting
    pre_verify = lockfile.verify(root)
    if not pre_verify.ok:
        raise BuildError("locked tests are already modified or missing; fix before building")

    # 3. Build prompt and run agent
    prompt = build_prompt(spec_path, root)
    name, command = config.command_for("builder")
    result = run_agent(name, command, prompt, root, timeout)
    if not result.ok:
        detail = result.stderr.strip()[-500:] or "no error output"
        raise BuildError(f"builder '{name}' exited {result.returncode}: {detail}")

    # 4. Verify locked tests were not modified
    post_verify = lockfile.verify(root)
    if not post_verify.ok:
        problems: list[str] = []
        for rel in post_verify.modified:
            problems.append(f"MODIFIED: {rel}")
        for rel in post_verify.missing:
            problems.append(f"MISSING: {rel}")
        raise BuildError("builder modified locked test files: " + ", ".join(problems))

    # 5. Run pytest on locked test files
    entries = lockfile.read_lock(root)
    test_files = sorted(entries.keys())
    proc = _run([sys.executable, "-m", "pytest", "-q", *test_files], root)
    if proc.returncode != 0:
        # Include last 500 chars of output for diagnosis
        tail = (proc.stdout + proc.stderr).strip()[-500:]
        raise BuildError(f"locked tests did not all pass (exit {proc.returncode}): {tail}")

    passed, total = _parse_pytest_summary(proc.stdout)

    # 6. Collect changed files
    untracked_after, changed_after = working_tree_changes(root)
    files_changed = sorted(untracked_after | changed_after)

    return BuildResult(
        agent=name,
        files_changed=files_changed,
        tests_passed=passed,
        )

mutants_x_build__mutmut['_mutmut_orig'] = x_build__mutmut_orig # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_1'] = x_build__mutmut_1 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_2'] = x_build__mutmut_2 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_3'] = x_build__mutmut_3 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_4'] = x_build__mutmut_4 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_5'] = x_build__mutmut_5 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_6'] = x_build__mutmut_6 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_7'] = x_build__mutmut_7 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_8'] = x_build__mutmut_8 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_9'] = x_build__mutmut_9 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_10'] = x_build__mutmut_10 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_11'] = x_build__mutmut_11 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_12'] = x_build__mutmut_12 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_13'] = x_build__mutmut_13 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_14'] = x_build__mutmut_14 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_15'] = x_build__mutmut_15 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_16'] = x_build__mutmut_16 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_17'] = x_build__mutmut_17 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_18'] = x_build__mutmut_18 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_19'] = x_build__mutmut_19 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_20'] = x_build__mutmut_20 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_21'] = x_build__mutmut_21 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_22'] = x_build__mutmut_22 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_23'] = x_build__mutmut_23 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_24'] = x_build__mutmut_24 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_25'] = x_build__mutmut_25 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_26'] = x_build__mutmut_26 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_27'] = x_build__mutmut_27 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_28'] = x_build__mutmut_28 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_29'] = x_build__mutmut_29 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_30'] = x_build__mutmut_30 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_31'] = x_build__mutmut_31 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_32'] = x_build__mutmut_32 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_33'] = x_build__mutmut_33 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_34'] = x_build__mutmut_34 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_35'] = x_build__mutmut_35 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_36'] = x_build__mutmut_36 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_37'] = x_build__mutmut_37 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_38'] = x_build__mutmut_38 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_39'] = x_build__mutmut_39 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_40'] = x_build__mutmut_40 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_41'] = x_build__mutmut_41 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_42'] = x_build__mutmut_42 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_43'] = x_build__mutmut_43 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_44'] = x_build__mutmut_44 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_45'] = x_build__mutmut_45 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_46'] = x_build__mutmut_46 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_47'] = x_build__mutmut_47 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_48'] = x_build__mutmut_48 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_49'] = x_build__mutmut_49 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_50'] = x_build__mutmut_50 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_51'] = x_build__mutmut_51 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_52'] = x_build__mutmut_52 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_53'] = x_build__mutmut_53 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_54'] = x_build__mutmut_54 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_55'] = x_build__mutmut_55 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_56'] = x_build__mutmut_56 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_57'] = x_build__mutmut_57 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_58'] = x_build__mutmut_58 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_59'] = x_build__mutmut_59 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_60'] = x_build__mutmut_60 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_61'] = x_build__mutmut_61 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_62'] = x_build__mutmut_62 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_63'] = x_build__mutmut_63 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_64'] = x_build__mutmut_64 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_65'] = x_build__mutmut_65 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_66'] = x_build__mutmut_66 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_67'] = x_build__mutmut_67 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_68'] = x_build__mutmut_68 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_69'] = x_build__mutmut_69 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_70'] = x_build__mutmut_70 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_71'] = x_build__mutmut_71 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_72'] = x_build__mutmut_72 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_73'] = x_build__mutmut_73 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_74'] = x_build__mutmut_74 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_75'] = x_build__mutmut_75 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_76'] = x_build__mutmut_76 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_77'] = x_build__mutmut_77 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_78'] = x_build__mutmut_78 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_79'] = x_build__mutmut_79 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_80'] = x_build__mutmut_80 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_81'] = x_build__mutmut_81 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_82'] = x_build__mutmut_82 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_83'] = x_build__mutmut_83 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_84'] = x_build__mutmut_84 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_85'] = x_build__mutmut_85 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_86'] = x_build__mutmut_86 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_87'] = x_build__mutmut_87 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_88'] = x_build__mutmut_88 # type: ignore # mutmut generated
mutants_x_build__mutmut['x_build__mutmut_89'] = x_build__mutmut_89 # type: ignore # mutmut generated
