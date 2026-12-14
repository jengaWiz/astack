"""Command-line entry point for astack."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from astack import lockfile

EXIT_OK = 0
EXIT_VIOLATION = 1
EXIT_ERROR = 2


def _cmd_lock(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def _cmd_verify(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(f"MODIFIED: {rel}", file=sys.stderr)
    for rel in result.missing:
        print(f"MISSING:  {rel}", file=sys.stderr)
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(args))
    except lockfile.LockError as exc:
        print(f"astack: {exc}", file=sys.stderr)
        return EXIT_ERROR


if __name__ == "__main__":
    raise SystemExit(main())
