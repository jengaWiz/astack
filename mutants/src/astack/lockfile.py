"""Protected-test lockfile.

Records a SHA-256 hash for each protected test file so CI can detect any edit
or deletion. New test files are allowed; changes to locked ones are not.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import cast

from astack.errors import AstackError

LOCK_PATH = Path(".astack") / "tests.lock"
LOCK_VERSION = 1
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class LockError(AstackError):
    """Raised when the lockfile is missing, malformed or unsafe."""


@dataclass(frozen=True)
class VerifyResult:
    modified: list[str] = field(default_factory=lambda: [])
    missing: list[str] = field(default_factory=lambda: [])

    @property
    def ok(self) -> bool:
        return not self.modified and not self.missing
mutants_x_hash_file__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_hash_file__mutmut)
def hash_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def x_hash_file__mutmut_orig(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def x_hash_file__mutmut_1(path: Path) -> str:
    return hashlib.sha256(None).hexdigest()

mutants_x_hash_file__mutmut['_mutmut_orig'] = x_hash_file__mutmut_orig # type: ignore # mutmut generated
mutants_x_hash_file__mutmut['x_hash_file__mutmut_1'] = x_hash_file__mutmut_1 # type: ignore # mutmut generated
mutants_x__inside__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__inside__mutmut)
def _inside(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return True


def x__inside__mutmut_orig(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return True


def x__inside__mutmut_1(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(None)
    except ValueError:
        return False
    return True


def x__inside__mutmut_2(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return True
    return True


def x__inside__mutmut_3(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return False

mutants_x__inside__mutmut['_mutmut_orig'] = x__inside__mutmut_orig # type: ignore # mutmut generated
mutants_x__inside__mutmut['x__inside__mutmut_1'] = x__inside__mutmut_1 # type: ignore # mutmut generated
mutants_x__inside__mutmut['x__inside__mutmut_2'] = x__inside__mutmut_2 # type: ignore # mutmut generated
mutants_x__inside__mutmut['x__inside__mutmut_3'] = x__inside__mutmut_3 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_collect_files__mutmut)
def collect_files(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_orig(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_1(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = None
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_2(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = None
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_3(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if (raw.is_absolute()) and False else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_4(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if (raw.is_absolute()) or True else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_5(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root * raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_6(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_7(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(None)
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_8(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_9(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(None, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_10(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, None):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_11(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_12(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, ):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_13(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(None)
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_14(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(None)
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_15(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob(None) if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_16(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("XX*.pyXX") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_17(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.PY") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_18(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(None)
    if not files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_19(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if files:
        raise LockError("no files to lock")
    return sorted(files)


def x_collect_files__mutmut_20(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError(None)
    return sorted(files)


def x_collect_files__mutmut_21(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("XXno files to lockXX")
    return sorted(files)


def x_collect_files__mutmut_22(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("NO FILES TO LOCK")
    return sorted(files)


def x_collect_files__mutmut_23(paths: Iterable[Path], root: Path) -> list[Path]:
    """Expand directories to their .py files and check every path exists inside root."""
    files: set[Path] = set()
    for raw in paths:
        path = raw if raw.is_absolute() else root / raw
        if not path.exists():
            raise LockError(f"path does not exist: {raw}")
        if not _inside(path, root):
            raise LockError(f"path is outside the repository: {raw}")
        if path.is_dir():
            files.update(p for p in path.rglob("*.py") if p.is_file())
        else:
            files.add(path)
    if not files:
        raise LockError("no files to lock")
    return sorted(None)

mutants_x_collect_files__mutmut['_mutmut_orig'] = x_collect_files__mutmut_orig # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_1'] = x_collect_files__mutmut_1 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_2'] = x_collect_files__mutmut_2 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_3'] = x_collect_files__mutmut_3 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_4'] = x_collect_files__mutmut_4 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_5'] = x_collect_files__mutmut_5 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_6'] = x_collect_files__mutmut_6 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_7'] = x_collect_files__mutmut_7 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_8'] = x_collect_files__mutmut_8 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_9'] = x_collect_files__mutmut_9 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_10'] = x_collect_files__mutmut_10 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_11'] = x_collect_files__mutmut_11 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_12'] = x_collect_files__mutmut_12 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_13'] = x_collect_files__mutmut_13 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_14'] = x_collect_files__mutmut_14 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_15'] = x_collect_files__mutmut_15 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_16'] = x_collect_files__mutmut_16 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_17'] = x_collect_files__mutmut_17 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_18'] = x_collect_files__mutmut_18 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_19'] = x_collect_files__mutmut_19 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_20'] = x_collect_files__mutmut_20 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_21'] = x_collect_files__mutmut_21 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_22'] = x_collect_files__mutmut_22 # type: ignore # mutmut generated
mutants_x_collect_files__mutmut['x_collect_files__mutmut_23'] = x_collect_files__mutmut_23 # type: ignore # mutmut generated
mutants_x_build_entries__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_entries__mutmut)
def build_entries(files: Iterable[Path], root: Path) -> dict[str, str]:
    root = root.resolve()
    return {f.resolve().relative_to(root).as_posix(): hash_file(f) for f in files}


def x_build_entries__mutmut_orig(files: Iterable[Path], root: Path) -> dict[str, str]:
    root = root.resolve()
    return {f.resolve().relative_to(root).as_posix(): hash_file(f) for f in files}


def x_build_entries__mutmut_1(files: Iterable[Path], root: Path) -> dict[str, str]:
    root = None
    return {f.resolve().relative_to(root).as_posix(): hash_file(f) for f in files}


def x_build_entries__mutmut_2(files: Iterable[Path], root: Path) -> dict[str, str]:
    root = root.resolve()
    return {f.resolve().relative_to(None).as_posix(): hash_file(f) for f in files}


def x_build_entries__mutmut_3(files: Iterable[Path], root: Path) -> dict[str, str]:
    root = root.resolve()
    return {f.resolve().relative_to(root).as_posix(): hash_file(None) for f in files}

mutants_x_build_entries__mutmut['_mutmut_orig'] = x_build_entries__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_entries__mutmut['x_build_entries__mutmut_1'] = x_build_entries__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_entries__mutmut['x_build_entries__mutmut_2'] = x_build_entries__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_entries__mutmut['x_build_entries__mutmut_3'] = x_build_entries__mutmut_3 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_write_lock__mutmut)
def write_lock(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_orig(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_1(entries: dict[str, str], root: Path) -> Path:
    lock = None
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_2(entries: dict[str, str], root: Path) -> Path:
    lock = root * LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_3(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=None, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_4(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=None)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_5(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_6(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, )
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_7(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=False, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_8(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=False)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_9(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = None
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_10(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"XXversionXX": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_11(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"VERSION": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_12(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "XXfilesXX": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_13(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "FILES": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_14(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(None)}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_15(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(None))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_16(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(None, encoding="utf-8")
    return lock


def x_write_lock__mutmut_17(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding=None)
    return lock


def x_write_lock__mutmut_18(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(encoding="utf-8")
    return lock


def x_write_lock__mutmut_19(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", )
    return lock


def x_write_lock__mutmut_20(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) - "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_21(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(None, indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_22(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=None) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_23(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(indent=2) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_24(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, ) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_25(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=3) + "\n", encoding="utf-8")
    return lock


def x_write_lock__mutmut_26(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "XX\nXX", encoding="utf-8")
    return lock


def x_write_lock__mutmut_27(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="XXutf-8XX")
    return lock


def x_write_lock__mutmut_28(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="UTF-8")
    return lock

mutants_x_write_lock__mutmut['_mutmut_orig'] = x_write_lock__mutmut_orig # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_1'] = x_write_lock__mutmut_1 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_2'] = x_write_lock__mutmut_2 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_3'] = x_write_lock__mutmut_3 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_4'] = x_write_lock__mutmut_4 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_5'] = x_write_lock__mutmut_5 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_6'] = x_write_lock__mutmut_6 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_7'] = x_write_lock__mutmut_7 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_8'] = x_write_lock__mutmut_8 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_9'] = x_write_lock__mutmut_9 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_10'] = x_write_lock__mutmut_10 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_11'] = x_write_lock__mutmut_11 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_12'] = x_write_lock__mutmut_12 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_13'] = x_write_lock__mutmut_13 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_14'] = x_write_lock__mutmut_14 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_15'] = x_write_lock__mutmut_15 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_16'] = x_write_lock__mutmut_16 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_17'] = x_write_lock__mutmut_17 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_18'] = x_write_lock__mutmut_18 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_19'] = x_write_lock__mutmut_19 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_20'] = x_write_lock__mutmut_20 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_21'] = x_write_lock__mutmut_21 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_22'] = x_write_lock__mutmut_22 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_23'] = x_write_lock__mutmut_23 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_24'] = x_write_lock__mutmut_24 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_25'] = x_write_lock__mutmut_25 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_26'] = x_write_lock__mutmut_26 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_27'] = x_write_lock__mutmut_27 # type: ignore # mutmut generated
mutants_x_write_lock__mutmut['x_write_lock__mutmut_28'] = x_write_lock__mutmut_28 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_read_lock__mutmut)
def read_lock(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_orig(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_1(root: Path) -> dict[str, str]:
    lock = None
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_2(root: Path) -> dict[str, str]:
    lock = root * LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_3(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_4(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(None)
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_5(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = None
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_6(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(None)
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_7(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding=None))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_8(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="XXutf-8XX"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_9(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="UTF-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_10(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(None) from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_11(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_12(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError(None)
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_13(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("XXlockfile must be a JSON objectXX")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_14(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a json object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_15(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("LOCKFILE MUST BE A JSON OBJECT")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_16(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = None
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_17(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast(None, raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_18(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", None)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_19(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast(raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_20(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", )
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_21(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("XXdict[str, object]XX", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_22(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("DICT[STR, OBJECT]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_23(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get(None) != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_24(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("XXversionXX") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_25(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("VERSION") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_26(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") == LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_27(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(None)
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_28(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = None
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_29(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get(None)
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_30(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("XXfilesXX")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_31(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("FILES")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_32(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_33(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError(None)
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_34(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("XXlockfile has no 'files' mappingXX")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_35(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("LOCKFILE HAS NO 'FILES' MAPPING")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_36(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = None
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_37(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast(None, files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_38(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", None)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_39(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast(files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_40(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", )
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_41(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("XXdict[object, object]XX", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_42(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("DICT[OBJECT, OBJECT]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_43(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = None
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_44(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) and not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_45(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_46(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = value
    return entries


def x_read_lock__mutmut_47(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError(None)
        entries[key] = value
    return entries


def x_read_lock__mutmut_48(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("XXlockfile entries must map paths to hash stringsXX")
        entries[key] = value
    return entries


def x_read_lock__mutmut_49(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("LOCKFILE ENTRIES MUST MAP PATHS TO HASH STRINGS")
        entries[key] = value
    return entries


def x_read_lock__mutmut_50(root: Path) -> dict[str, str]:
    lock = root / LOCK_PATH
    if not lock.exists():
        raise LockError(f"no lockfile at {LOCK_PATH.as_posix()}")
    try:
        raw: object = json.loads(lock.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LockError(f"lockfile is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise LockError("lockfile must be a JSON object")
    data = cast("dict[str, object]", raw)
    if data.get("version") != LOCK_VERSION:
        raise LockError(f"unsupported lockfile format (expected version {LOCK_VERSION})")
    files_obj = data.get("files")
    if not isinstance(files_obj, dict):
        raise LockError("lockfile has no 'files' mapping")
    files = cast("dict[object, object]", files_obj)
    entries: dict[str, str] = {}
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise LockError("lockfile entries must map paths to hash strings")
        entries[key] = None
    return entries

mutants_x_read_lock__mutmut['_mutmut_orig'] = x_read_lock__mutmut_orig # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_1'] = x_read_lock__mutmut_1 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_2'] = x_read_lock__mutmut_2 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_3'] = x_read_lock__mutmut_3 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_4'] = x_read_lock__mutmut_4 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_5'] = x_read_lock__mutmut_5 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_6'] = x_read_lock__mutmut_6 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_7'] = x_read_lock__mutmut_7 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_8'] = x_read_lock__mutmut_8 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_9'] = x_read_lock__mutmut_9 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_10'] = x_read_lock__mutmut_10 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_11'] = x_read_lock__mutmut_11 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_12'] = x_read_lock__mutmut_12 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_13'] = x_read_lock__mutmut_13 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_14'] = x_read_lock__mutmut_14 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_15'] = x_read_lock__mutmut_15 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_16'] = x_read_lock__mutmut_16 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_17'] = x_read_lock__mutmut_17 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_18'] = x_read_lock__mutmut_18 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_19'] = x_read_lock__mutmut_19 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_20'] = x_read_lock__mutmut_20 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_21'] = x_read_lock__mutmut_21 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_22'] = x_read_lock__mutmut_22 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_23'] = x_read_lock__mutmut_23 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_24'] = x_read_lock__mutmut_24 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_25'] = x_read_lock__mutmut_25 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_26'] = x_read_lock__mutmut_26 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_27'] = x_read_lock__mutmut_27 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_28'] = x_read_lock__mutmut_28 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_29'] = x_read_lock__mutmut_29 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_30'] = x_read_lock__mutmut_30 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_31'] = x_read_lock__mutmut_31 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_32'] = x_read_lock__mutmut_32 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_33'] = x_read_lock__mutmut_33 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_34'] = x_read_lock__mutmut_34 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_35'] = x_read_lock__mutmut_35 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_36'] = x_read_lock__mutmut_36 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_37'] = x_read_lock__mutmut_37 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_38'] = x_read_lock__mutmut_38 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_39'] = x_read_lock__mutmut_39 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_40'] = x_read_lock__mutmut_40 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_41'] = x_read_lock__mutmut_41 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_42'] = x_read_lock__mutmut_42 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_43'] = x_read_lock__mutmut_43 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_44'] = x_read_lock__mutmut_44 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_45'] = x_read_lock__mutmut_45 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_46'] = x_read_lock__mutmut_46 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_47'] = x_read_lock__mutmut_47 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_48'] = x_read_lock__mutmut_48 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_49'] = x_read_lock__mutmut_49 # type: ignore # mutmut generated
mutants_x_read_lock__mutmut['x_read_lock__mutmut_50'] = x_read_lock__mutmut_50 # type: ignore # mutmut generated
mutants_x_verify__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_verify__mutmut)
def verify(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_orig(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_1(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = None
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_2(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = None
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_3(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(None):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_4(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(None).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_5(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = None
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_6(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root * rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_7(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_8(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(None, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_9(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, None):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_10(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_11(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, ):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_12(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(None)
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_13(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_14(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(None)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_15(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(None) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_16(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) == expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_17(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(None)
    return VerifyResult(modified=modified, missing=missing)


def x_verify__mutmut_18(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=None, missing=missing)


def x_verify__mutmut_19(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, missing=None)


def x_verify__mutmut_20(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(missing=missing)


def x_verify__mutmut_21(root: Path) -> VerifyResult:
    """Compare every locked file against its recorded hash."""
    modified: list[str] = []
    missing: list[str] = []
    for rel, expected in sorted(read_lock(root).items()):
        path = root / rel
        if not _inside(path, root):
            raise LockError(f"locked path escapes the repository: {rel}")
        if not path.is_file():
            missing.append(rel)
        elif hash_file(path) != expected:
            modified.append(rel)
    return VerifyResult(modified=modified, )

mutants_x_verify__mutmut['_mutmut_orig'] = x_verify__mutmut_orig # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_1'] = x_verify__mutmut_1 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_2'] = x_verify__mutmut_2 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_3'] = x_verify__mutmut_3 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_4'] = x_verify__mutmut_4 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_5'] = x_verify__mutmut_5 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_6'] = x_verify__mutmut_6 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_7'] = x_verify__mutmut_7 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_8'] = x_verify__mutmut_8 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_9'] = x_verify__mutmut_9 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_10'] = x_verify__mutmut_10 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_11'] = x_verify__mutmut_11 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_12'] = x_verify__mutmut_12 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_13'] = x_verify__mutmut_13 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_14'] = x_verify__mutmut_14 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_15'] = x_verify__mutmut_15 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_16'] = x_verify__mutmut_16 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_17'] = x_verify__mutmut_17 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_18'] = x_verify__mutmut_18 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_19'] = x_verify__mutmut_19 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_20'] = x_verify__mutmut_20 # type: ignore # mutmut generated
mutants_x_verify__mutmut['x_verify__mutmut_21'] = x_verify__mutmut_21 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_add_to_lock__mutmut)
def add_to_lock(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_orig(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_1(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = None
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_2(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root * LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_3(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = None
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_4(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if (lock.exists()) and False else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_5(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if (lock.exists()) or True else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_6(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(None) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_7(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(None)
    return write_lock(entries, root)


def x_add_to_lock__mutmut_8(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(None, root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_9(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), None))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_10(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_11(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), ))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_12(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(None, root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_13(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, None), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_14(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(root), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_15(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, ), root))
    return write_lock(entries, root)


def x_add_to_lock__mutmut_16(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(None, root)


def x_add_to_lock__mutmut_17(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, None)


def x_add_to_lock__mutmut_18(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(root)


def x_add_to_lock__mutmut_19(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, )

mutants_x_add_to_lock__mutmut['_mutmut_orig'] = x_add_to_lock__mutmut_orig # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_1'] = x_add_to_lock__mutmut_1 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_2'] = x_add_to_lock__mutmut_2 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_3'] = x_add_to_lock__mutmut_3 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_4'] = x_add_to_lock__mutmut_4 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_5'] = x_add_to_lock__mutmut_5 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_6'] = x_add_to_lock__mutmut_6 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_7'] = x_add_to_lock__mutmut_7 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_8'] = x_add_to_lock__mutmut_8 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_9'] = x_add_to_lock__mutmut_9 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_10'] = x_add_to_lock__mutmut_10 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_11'] = x_add_to_lock__mutmut_11 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_12'] = x_add_to_lock__mutmut_12 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_13'] = x_add_to_lock__mutmut_13 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_14'] = x_add_to_lock__mutmut_14 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_15'] = x_add_to_lock__mutmut_15 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_16'] = x_add_to_lock__mutmut_16 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_17'] = x_add_to_lock__mutmut_17 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_18'] = x_add_to_lock__mutmut_18 # type: ignore # mutmut generated
mutants_x_add_to_lock__mutmut['x_add_to_lock__mutmut_19'] = x_add_to_lock__mutmut_19 # type: ignore # mutmut generated
