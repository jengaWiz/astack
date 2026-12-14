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


class LockError(AstackError):
    """Raised when the lockfile is missing, malformed or unsafe."""


@dataclass(frozen=True)
class VerifyResult:
    modified: list[str] = field(default_factory=lambda: [])
    missing: list[str] = field(default_factory=lambda: [])

    @property
    def ok(self) -> bool:
        return not self.modified and not self.missing


def hash_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _inside(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return True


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


def build_entries(files: Iterable[Path], root: Path) -> dict[str, str]:
    root = root.resolve()
    return {f.resolve().relative_to(root).as_posix(): hash_file(f) for f in files}


def write_lock(entries: dict[str, str], root: Path) -> Path:
    lock = root / LOCK_PATH
    lock.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": LOCK_VERSION, "files": dict(sorted(entries.items()))}
    lock.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return lock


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


def add_to_lock(paths: Iterable[Path], root: Path) -> Path:
    """Add files to the lock, keeping every entry already locked."""
    lock = root / LOCK_PATH
    entries = read_lock(root) if lock.exists() else {}
    entries.update(build_entries(collect_files(paths, root), root))
    return write_lock(entries, root)
