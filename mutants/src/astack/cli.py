"""Command-line entry point for astack."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from astack import lockfile
from astack.agents import DEFAULT_TIMEOUT_SECONDS
from astack.build import build
from astack.config import load_config
from astack.errors import AstackError
from astack.review import review
from astack.run import run
from astack.write_tests import write_tests

EXIT_OK = 0
EXIT_VIOLATION = 1
EXIT_ERROR = 2
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x__cmd_lock__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cmd_lock__mutmut)
def _cmd_lock(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_orig(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_1(args: argparse.Namespace) -> int:
    root: Path = None
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_2(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = None
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_3(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = None
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_4(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(None, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_5(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, None)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_6(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_7(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, )
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_8(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = None
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_9(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(None, root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_10(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), None)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_11(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_12(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), )
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_13(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(None, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_14(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, None), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_15(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_16(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, ), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_lock__mutmut_17(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(None)
    return EXIT_OK


def x__cmd_lock__mutmut_18(args: argparse.Namespace) -> int:
    root: Path = args.root
    paths: list[Path] = args.paths
    files = lockfile.collect_files(paths, root)
    lock = lockfile.write_lock(lockfile.build_entries(files, root), root)
    print(f"Locked {len(files)} test file(s) in {lock.relative_to(None).as_posix()}")
    return EXIT_OK

mutants_x__cmd_lock__mutmut['_mutmut_orig'] = x__cmd_lock__mutmut_orig # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_1'] = x__cmd_lock__mutmut_1 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_2'] = x__cmd_lock__mutmut_2 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_3'] = x__cmd_lock__mutmut_3 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_4'] = x__cmd_lock__mutmut_4 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_5'] = x__cmd_lock__mutmut_5 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_6'] = x__cmd_lock__mutmut_6 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_7'] = x__cmd_lock__mutmut_7 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_8'] = x__cmd_lock__mutmut_8 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_9'] = x__cmd_lock__mutmut_9 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_10'] = x__cmd_lock__mutmut_10 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_11'] = x__cmd_lock__mutmut_11 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_12'] = x__cmd_lock__mutmut_12 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_13'] = x__cmd_lock__mutmut_13 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_14'] = x__cmd_lock__mutmut_14 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_15'] = x__cmd_lock__mutmut_15 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_16'] = x__cmd_lock__mutmut_16 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_17'] = x__cmd_lock__mutmut_17 # type: ignore # mutmut generated
mutants_x__cmd_lock__mutmut['x__cmd_lock__mutmut_18'] = x__cmd_lock__mutmut_18 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cmd_verify__mutmut)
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


def x__cmd_verify__mutmut_orig(args: argparse.Namespace) -> int:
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


def x__cmd_verify__mutmut_1(args: argparse.Namespace) -> int:
    root: Path = None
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


def x__cmd_verify__mutmut_2(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = None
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


def x__cmd_verify__mutmut_3(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(None)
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


def x__cmd_verify__mutmut_4(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print(None)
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


def x__cmd_verify__mutmut_5(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("XXProtected tests unchanged.XX")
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


def x__cmd_verify__mutmut_6(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("protected tests unchanged.")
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


def x__cmd_verify__mutmut_7(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("PROTECTED TESTS UNCHANGED.")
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


def x__cmd_verify__mutmut_8(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(None, file=sys.stderr)
    for rel in result.missing:
        print(f"MISSING:  {rel}", file=sys.stderr)
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_9(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(f"MODIFIED: {rel}", file=None)
    for rel in result.missing:
        print(f"MISSING:  {rel}", file=sys.stderr)
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_10(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(file=sys.stderr)
    for rel in result.missing:
        print(f"MISSING:  {rel}", file=sys.stderr)
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_11(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(f"MODIFIED: {rel}", )
    for rel in result.missing:
        print(f"MISSING:  {rel}", file=sys.stderr)
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_12(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(f"MODIFIED: {rel}", file=sys.stderr)
    for rel in result.missing:
        print(None, file=sys.stderr)
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_13(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(f"MODIFIED: {rel}", file=sys.stderr)
    for rel in result.missing:
        print(f"MISSING:  {rel}", file=None)
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_14(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(f"MODIFIED: {rel}", file=sys.stderr)
    for rel in result.missing:
        print(file=sys.stderr)
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_15(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = lockfile.verify(root)
    if result.ok:
        print("Protected tests unchanged.")
        return EXIT_OK
    for rel in result.modified:
        print(f"MODIFIED: {rel}", file=sys.stderr)
    for rel in result.missing:
        print(f"MISSING:  {rel}", )
    print(
        "Protected tests were changed. If a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_16(args: argparse.Namespace) -> int:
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
        None,
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_17(args: argparse.Namespace) -> int:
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
        file=None,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_18(args: argparse.Namespace) -> int:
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
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_19(args: argparse.Namespace) -> int:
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
        )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_20(args: argparse.Namespace) -> int:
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
        "XXProtected tests were changed. If a locked test is wrong, raise a test dispute; XX"
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_21(args: argparse.Namespace) -> int:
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
        "protected tests were changed. if a locked test is wrong, raise a test dispute; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_22(args: argparse.Namespace) -> int:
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
        "PROTECTED TESTS WERE CHANGED. IF A LOCKED TEST IS WRONG, RAISE A TEST DISPUTE; "
        "only a maintainer may fix it and re-lock.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_23(args: argparse.Namespace) -> int:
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
        "XXonly a maintainer may fix it and re-lock.XX",
        file=sys.stderr,
    )
    return EXIT_VIOLATION


def x__cmd_verify__mutmut_24(args: argparse.Namespace) -> int:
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
        "ONLY A MAINTAINER MAY FIX IT AND RE-LOCK.",
        file=sys.stderr,
    )
    return EXIT_VIOLATION

mutants_x__cmd_verify__mutmut['_mutmut_orig'] = x__cmd_verify__mutmut_orig # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_1'] = x__cmd_verify__mutmut_1 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_2'] = x__cmd_verify__mutmut_2 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_3'] = x__cmd_verify__mutmut_3 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_4'] = x__cmd_verify__mutmut_4 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_5'] = x__cmd_verify__mutmut_5 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_6'] = x__cmd_verify__mutmut_6 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_7'] = x__cmd_verify__mutmut_7 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_8'] = x__cmd_verify__mutmut_8 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_9'] = x__cmd_verify__mutmut_9 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_10'] = x__cmd_verify__mutmut_10 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_11'] = x__cmd_verify__mutmut_11 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_12'] = x__cmd_verify__mutmut_12 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_13'] = x__cmd_verify__mutmut_13 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_14'] = x__cmd_verify__mutmut_14 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_15'] = x__cmd_verify__mutmut_15 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_16'] = x__cmd_verify__mutmut_16 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_17'] = x__cmd_verify__mutmut_17 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_18'] = x__cmd_verify__mutmut_18 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_19'] = x__cmd_verify__mutmut_19 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_20'] = x__cmd_verify__mutmut_20 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_21'] = x__cmd_verify__mutmut_21 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_22'] = x__cmd_verify__mutmut_22 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_23'] = x__cmd_verify__mutmut_23 # type: ignore # mutmut generated
mutants_x__cmd_verify__mutmut['x__cmd_verify__mutmut_24'] = x__cmd_verify__mutmut_24 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cmd_build__mutmut)
def _cmd_build(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_orig(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_1(args: argparse.Namespace) -> int:
    root: Path = None
    config = load_config(root)
    result = build(args.spec, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_2(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = None
    result = build(args.spec, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_3(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(None)
    result = build(args.spec, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_4(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = None
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_5(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(None, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_6(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, None, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_7(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, None, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_8(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, config, None)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_9(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_10(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_11(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_12(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, config, )
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_13(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, config, args.timeout)
    print(None)
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_14(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(None)
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def x__cmd_build__mutmut_15(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(None)
    return EXIT_OK

mutants_x__cmd_build__mutmut['_mutmut_orig'] = x__cmd_build__mutmut_orig # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_1'] = x__cmd_build__mutmut_1 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_2'] = x__cmd_build__mutmut_2 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_3'] = x__cmd_build__mutmut_3 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_4'] = x__cmd_build__mutmut_4 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_5'] = x__cmd_build__mutmut_5 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_6'] = x__cmd_build__mutmut_6 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_7'] = x__cmd_build__mutmut_7 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_8'] = x__cmd_build__mutmut_8 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_9'] = x__cmd_build__mutmut_9 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_10'] = x__cmd_build__mutmut_10 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_11'] = x__cmd_build__mutmut_11 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_12'] = x__cmd_build__mutmut_12 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_13'] = x__cmd_build__mutmut_13 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_14'] = x__cmd_build__mutmut_14 # type: ignore # mutmut generated
mutants_x__cmd_build__mutmut['x__cmd_build__mutmut_15'] = x__cmd_build__mutmut_15 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cmd_write_tests__mutmut)
def _cmd_write_tests(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_orig(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_1(args: argparse.Namespace) -> int:
    root: Path = None
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_2(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = None
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_3(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(None)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_4(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = None
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_5(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(None, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_6(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, None, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_7(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, None, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_8(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, None, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_9(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, None)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_10(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_11(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_12(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_13(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_14(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, )
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_15(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(None)
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_16(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(None)
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_write_tests__mutmut_17(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(None)
    return EXIT_OK


def x__cmd_write_tests__mutmut_18(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(None).as_posix()}")
    return EXIT_OK

mutants_x__cmd_write_tests__mutmut['_mutmut_orig'] = x__cmd_write_tests__mutmut_orig # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_1'] = x__cmd_write_tests__mutmut_1 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_2'] = x__cmd_write_tests__mutmut_2 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_3'] = x__cmd_write_tests__mutmut_3 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_4'] = x__cmd_write_tests__mutmut_4 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_5'] = x__cmd_write_tests__mutmut_5 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_6'] = x__cmd_write_tests__mutmut_6 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_7'] = x__cmd_write_tests__mutmut_7 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_8'] = x__cmd_write_tests__mutmut_8 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_9'] = x__cmd_write_tests__mutmut_9 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_10'] = x__cmd_write_tests__mutmut_10 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_11'] = x__cmd_write_tests__mutmut_11 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_12'] = x__cmd_write_tests__mutmut_12 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_13'] = x__cmd_write_tests__mutmut_13 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_14'] = x__cmd_write_tests__mutmut_14 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_15'] = x__cmd_write_tests__mutmut_15 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_16'] = x__cmd_write_tests__mutmut_16 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_17'] = x__cmd_write_tests__mutmut_17 # type: ignore # mutmut generated
mutants_x__cmd_write_tests__mutmut['x__cmd_write_tests__mutmut_18'] = x__cmd_write_tests__mutmut_18 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cmd_review__mutmut)
def _cmd_review(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_orig(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_1(args: argparse.Namespace) -> int:
    root: Path = None
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_2(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = None
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_3(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(None)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_4(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = None
    result = review(args.spec, root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_5(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = None
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_6(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(None, root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_7(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, None, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_8(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, None, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_9(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, None, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_10(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, None, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_11(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, None)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_12(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_13(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_14(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_15(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_16(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_17(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, )
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(root).as_posix()}"
    )
    return EXIT_OK


def x__cmd_review__mutmut_18(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, args.timeout)
    print(
        None
    )
    return EXIT_OK


def x__cmd_review__mutmut_19(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    diff_file: Path | None = args.diff_file
    result = review(args.spec, root, config, diff_file, args.base, args.timeout)
    print(
        f"Reviewer '{result.agent}' findings written to "
        f"{result.output_path.relative_to(None).as_posix()}"
    )
    return EXIT_OK

mutants_x__cmd_review__mutmut['_mutmut_orig'] = x__cmd_review__mutmut_orig # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_1'] = x__cmd_review__mutmut_1 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_2'] = x__cmd_review__mutmut_2 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_3'] = x__cmd_review__mutmut_3 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_4'] = x__cmd_review__mutmut_4 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_5'] = x__cmd_review__mutmut_5 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_6'] = x__cmd_review__mutmut_6 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_7'] = x__cmd_review__mutmut_7 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_8'] = x__cmd_review__mutmut_8 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_9'] = x__cmd_review__mutmut_9 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_10'] = x__cmd_review__mutmut_10 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_11'] = x__cmd_review__mutmut_11 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_12'] = x__cmd_review__mutmut_12 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_13'] = x__cmd_review__mutmut_13 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_14'] = x__cmd_review__mutmut_14 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_15'] = x__cmd_review__mutmut_15 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_16'] = x__cmd_review__mutmut_16 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_17'] = x__cmd_review__mutmut_17 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_18'] = x__cmd_review__mutmut_18 # type: ignore # mutmut generated
mutants_x__cmd_review__mutmut['x__cmd_review__mutmut_19'] = x__cmd_review__mutmut_19 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cmd_run__mutmut)
def _cmd_run(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_orig(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_1(args: argparse.Namespace) -> int:
    root: Path = None
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_2(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = None
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_3(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(None)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_4(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = None
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_5(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(None, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_6(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, None, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_7(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, None, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_8(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, None, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_9(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, None, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_10(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, None)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_11(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_12(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_13(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_14(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_15(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_16(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, )
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_17(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(None)
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_18(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(None)
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_19(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(None)
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


def x__cmd_run__mutmut_20(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(None)
    return EXIT_OK


def x__cmd_run__mutmut_21(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(None).as_posix()}")
    return EXIT_OK

mutants_x__cmd_run__mutmut['_mutmut_orig'] = x__cmd_run__mutmut_orig # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_1'] = x__cmd_run__mutmut_1 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_2'] = x__cmd_run__mutmut_2 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_3'] = x__cmd_run__mutmut_3 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_4'] = x__cmd_run__mutmut_4 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_5'] = x__cmd_run__mutmut_5 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_6'] = x__cmd_run__mutmut_6 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_7'] = x__cmd_run__mutmut_7 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_8'] = x__cmd_run__mutmut_8 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_9'] = x__cmd_run__mutmut_9 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_10'] = x__cmd_run__mutmut_10 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_11'] = x__cmd_run__mutmut_11 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_12'] = x__cmd_run__mutmut_12 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_13'] = x__cmd_run__mutmut_13 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_14'] = x__cmd_run__mutmut_14 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_15'] = x__cmd_run__mutmut_15 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_16'] = x__cmd_run__mutmut_16 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_17'] = x__cmd_run__mutmut_17 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_18'] = x__cmd_run__mutmut_18 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_19'] = x__cmd_run__mutmut_19 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_20'] = x__cmd_run__mutmut_20 # type: ignore # mutmut generated
mutants_x__cmd_run__mutmut['x__cmd_run__mutmut_21'] = x__cmd_run__mutmut_21 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_parser__mutmut)
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_orig() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_1() -> argparse.ArgumentParser:
    parser = None
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_2() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog=None, description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_3() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=None)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_4() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_5() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", )
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_6() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="XXastackXX", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_7() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ASTACK", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_8() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument(None, type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_9() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=None, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_10() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=None, help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_11() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help=None)
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_12() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument(type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_13() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_14() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_15() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), )
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_16() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("XX--rootXX", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_17() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--ROOT", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_18() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(None), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_19() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("XX.XX"), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_20() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="XXrepository rootXX")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_21() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="REPOSITORY ROOT")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_22() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = None

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_23() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest=None, required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_24() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=None)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_25() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_26() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", )

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_27() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="XXcommandXX", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_28() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="COMMAND", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_29() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=False)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_30() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = None
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_31() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser(None, help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_32() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help=None)
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_33() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser(help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_34() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", )
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_35() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("XXlockXX", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_36() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("LOCK", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_37() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="XXrecord hashes of protected test filesXX")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_38() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="RECORD HASHES OF PROTECTED TEST FILES")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_39() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument(None, nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_40() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs=None, type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_41() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=None, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_42() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help=None)
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_43() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument(nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_44() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_45() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_46() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, )
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_47() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("XXpathsXX", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_48() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("PATHS", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_49() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="XX+XX", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_50() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="XXtest files or directoriesXX")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_51() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="TEST FILES OR DIRECTORIES")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_52() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=None)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_53() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = None
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_54() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser(None, help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_55() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help=None)
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_56() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser(help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_57() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", )
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_58() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("XXverifyXX", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_59() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("VERIFY", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_60() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="XXfail if any protected test changedXX")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_61() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="FAIL IF ANY PROTECTED TEST CHANGED")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_62() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=None)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_63() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = None
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_64() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        None, help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_65() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help=None
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_66() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_67() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_68() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "XXwrite-testsXX", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_69() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "WRITE-TESTS", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_70() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="XXhave the test-writer agent write failing tests from a specXX"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_71() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="HAVE THE TEST-WRITER AGENT WRITE FAILING TESTS FROM A SPEC"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_72() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument(None, type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_73() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=None, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_74() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help=None)
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_75() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument(type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_76() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_77() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, )
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_78() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("XXspecXX", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_79() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("SPEC", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_80() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="XXspec file with acceptance criteriaXX")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_81() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="SPEC FILE WITH ACCEPTANCE CRITERIA")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_82() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument(None, default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_83() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default=None, help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_84() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help=None)
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_85() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument(default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_86() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_87() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", )
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_88() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("XX--tests-dirXX", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_89() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--TESTS-DIR", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_90() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="XXtestsXX", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_91() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="TESTS", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_92() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="XXwhere new tests goXX")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_93() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="WHERE NEW TESTS GO")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_94() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        None, type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_95() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=None, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_96() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=None, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_97() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help=None
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_98() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_99() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_100() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_101() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_102() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "XX--timeoutXX", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_103() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--TIMEOUT", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_104() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="XXagent timeout in secondsXX"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_105() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="AGENT TIMEOUT IN SECONDS"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_106() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=None)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_107() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = None
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_108() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser(None, help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_109() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help=None)
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_110() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser(help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_111() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", )
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_112() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("XXbuildXX", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_113() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("BUILD", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_114() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="XXhave the builder agent implement the featureXX")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_115() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="HAVE THE BUILDER AGENT IMPLEMENT THE FEATURE")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_116() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument(None, type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_117() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=None, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_118() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help=None)
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_119() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument(type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_120() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_121() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, )
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_122() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("XXspecXX", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_123() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("SPEC", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_124() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="XXspec file with acceptance criteriaXX")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_125() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="SPEC FILE WITH ACCEPTANCE CRITERIA")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_126() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        None, type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_127() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=None, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_128() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=None, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_129() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help=None
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_130() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_131() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_132() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_133() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_134() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "XX--timeoutXX", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_135() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--TIMEOUT", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_136() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="XXagent timeout in secondsXX"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_137() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="AGENT TIMEOUT IN SECONDS"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_138() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=None)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_139() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = None
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_140() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser(None, help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_141() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help=None)
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_142() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser(help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_143() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", )
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_144() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("XXreviewXX", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_145() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("REVIEW", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_146() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="XXhave the reviewer agent review a diff against a specXX")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_147() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="HAVE THE REVIEWER AGENT REVIEW A DIFF AGAINST A SPEC")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_148() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument(None, type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_149() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=None, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_150() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help=None)
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_151() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument(type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_152() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_153() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, )
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_154() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("XXspecXX", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_155() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("SPEC", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_156() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="XXspec file with acceptance criteriaXX")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_157() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="SPEC FILE WITH ACCEPTANCE CRITERIA")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_158() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument(None, type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_159() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=None, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_160() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help=None)
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_161() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument(type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_162() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_163() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_164() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, )
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_165() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("XX--diff-fileXX", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_166() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--DIFF-FILE", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_167() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="XXpath to diff fileXX")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_168() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="PATH TO DIFF FILE")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_169() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument(None, default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_170() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default=None, help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_171() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help=None)
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_172() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument(default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_173() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_174() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", )
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_175() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("XX--baseXX", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_176() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--BASE", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_177() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="XXmainXX", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_178() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="MAIN", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_179() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="XXbase branch for git diff (default: main)XX")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_180() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="BASE BRANCH FOR GIT DIFF (DEFAULT: MAIN)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_181() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        None, type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_182() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=None, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_183() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=None, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_184() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help=None
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_185() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_186() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_187() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_188() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_189() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "XX--timeoutXX", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_190() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--TIMEOUT", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_191() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="XXagent timeout in secondsXX"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_192() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="AGENT TIMEOUT IN SECONDS"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_193() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=None)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_194() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = None
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_195() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser(None, help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_196() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help=None)
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_197() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser(help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_198() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", )
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_199() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("XXrunXX", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_200() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("RUN", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_201() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="XXrun the full pipeline: write-tests → build → reviewXX")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_202() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="RUN THE FULL PIPELINE: WRITE-TESTS → BUILD → REVIEW")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_203() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument(None, type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_204() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=None, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_205() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help=None)
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_206() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument(type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_207() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_208() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, )
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_209() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("XXspecXX", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_210() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("SPEC", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_211() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="XXspec file with acceptance criteriaXX")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_212() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="SPEC FILE WITH ACCEPTANCE CRITERIA")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_213() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument(None, default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_214() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default=None, help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_215() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help=None)
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_216() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument(default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_217() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_218() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", )
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_219() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("XX--tests-dirXX", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_220() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--TESTS-DIR", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_221() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="XXtestsXX", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_222() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="TESTS", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_223() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="XXwhere new tests goXX")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_224() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="WHERE NEW TESTS GO")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_225() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument(None, default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_226() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default=None, help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_227() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help=None)
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_228() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument(default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_229() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_230() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", )
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_231() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("XX--baseXX", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_232() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--BASE", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_233() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="XXmainXX", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_234() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="MAIN", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_235() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="XXbase branch for git diff (default: main)XX")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_236() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="BASE BRANCH FOR GIT DIFF (DEFAULT: MAIN)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_237() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        None, type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_238() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=None, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_239() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=None, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_240() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help=None
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_241() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_242() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_243() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_244() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_245() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "XX--timeoutXX", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_246() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--TIMEOUT", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_247() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="XXagent timeout in secondsXX"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_248() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="AGENT TIMEOUT IN SECONDS"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def x_build_parser__mutmut_249() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="astack", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    lock = sub.add_parser("lock", help="record hashes of protected test files")
    lock.add_argument("paths", nargs="+", type=Path, help="test files or directories")
    lock.set_defaults(handler=_cmd_lock)

    check = sub.add_parser("verify", help="fail if any protected test changed")
    check.set_defaults(handler=_cmd_verify)

    tests = sub.add_parser(
        "write-tests", help="have the test-writer agent write failing tests from a spec"
    )
    tests.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    tests.add_argument("--tests-dir", default="tests", help="where new tests go")
    tests.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    tests.set_defaults(handler=_cmd_write_tests)

    build_cmd = sub.add_parser("build", help="have the builder agent implement the feature")
    build_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    build_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    build_cmd.set_defaults(handler=_cmd_build)

    rev = sub.add_parser("review", help="have the reviewer agent review a diff against a spec")
    rev.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    rev.add_argument("--diff-file", type=Path, default=None, help="path to diff file")
    rev.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    rev.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    rev.set_defaults(handler=_cmd_review)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=None)
    return parser

mutants_x_build_parser__mutmut['_mutmut_orig'] = x_build_parser__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_1'] = x_build_parser__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_2'] = x_build_parser__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_3'] = x_build_parser__mutmut_3 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_4'] = x_build_parser__mutmut_4 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_5'] = x_build_parser__mutmut_5 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_6'] = x_build_parser__mutmut_6 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_7'] = x_build_parser__mutmut_7 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_8'] = x_build_parser__mutmut_8 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_9'] = x_build_parser__mutmut_9 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_10'] = x_build_parser__mutmut_10 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_11'] = x_build_parser__mutmut_11 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_12'] = x_build_parser__mutmut_12 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_13'] = x_build_parser__mutmut_13 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_14'] = x_build_parser__mutmut_14 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_15'] = x_build_parser__mutmut_15 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_16'] = x_build_parser__mutmut_16 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_17'] = x_build_parser__mutmut_17 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_18'] = x_build_parser__mutmut_18 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_19'] = x_build_parser__mutmut_19 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_20'] = x_build_parser__mutmut_20 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_21'] = x_build_parser__mutmut_21 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_22'] = x_build_parser__mutmut_22 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_23'] = x_build_parser__mutmut_23 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_24'] = x_build_parser__mutmut_24 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_25'] = x_build_parser__mutmut_25 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_26'] = x_build_parser__mutmut_26 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_27'] = x_build_parser__mutmut_27 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_28'] = x_build_parser__mutmut_28 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_29'] = x_build_parser__mutmut_29 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_30'] = x_build_parser__mutmut_30 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_31'] = x_build_parser__mutmut_31 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_32'] = x_build_parser__mutmut_32 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_33'] = x_build_parser__mutmut_33 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_34'] = x_build_parser__mutmut_34 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_35'] = x_build_parser__mutmut_35 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_36'] = x_build_parser__mutmut_36 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_37'] = x_build_parser__mutmut_37 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_38'] = x_build_parser__mutmut_38 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_39'] = x_build_parser__mutmut_39 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_40'] = x_build_parser__mutmut_40 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_41'] = x_build_parser__mutmut_41 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_42'] = x_build_parser__mutmut_42 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_43'] = x_build_parser__mutmut_43 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_44'] = x_build_parser__mutmut_44 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_45'] = x_build_parser__mutmut_45 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_46'] = x_build_parser__mutmut_46 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_47'] = x_build_parser__mutmut_47 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_48'] = x_build_parser__mutmut_48 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_49'] = x_build_parser__mutmut_49 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_50'] = x_build_parser__mutmut_50 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_51'] = x_build_parser__mutmut_51 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_52'] = x_build_parser__mutmut_52 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_53'] = x_build_parser__mutmut_53 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_54'] = x_build_parser__mutmut_54 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_55'] = x_build_parser__mutmut_55 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_56'] = x_build_parser__mutmut_56 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_57'] = x_build_parser__mutmut_57 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_58'] = x_build_parser__mutmut_58 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_59'] = x_build_parser__mutmut_59 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_60'] = x_build_parser__mutmut_60 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_61'] = x_build_parser__mutmut_61 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_62'] = x_build_parser__mutmut_62 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_63'] = x_build_parser__mutmut_63 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_64'] = x_build_parser__mutmut_64 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_65'] = x_build_parser__mutmut_65 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_66'] = x_build_parser__mutmut_66 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_67'] = x_build_parser__mutmut_67 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_68'] = x_build_parser__mutmut_68 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_69'] = x_build_parser__mutmut_69 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_70'] = x_build_parser__mutmut_70 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_71'] = x_build_parser__mutmut_71 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_72'] = x_build_parser__mutmut_72 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_73'] = x_build_parser__mutmut_73 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_74'] = x_build_parser__mutmut_74 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_75'] = x_build_parser__mutmut_75 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_76'] = x_build_parser__mutmut_76 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_77'] = x_build_parser__mutmut_77 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_78'] = x_build_parser__mutmut_78 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_79'] = x_build_parser__mutmut_79 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_80'] = x_build_parser__mutmut_80 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_81'] = x_build_parser__mutmut_81 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_82'] = x_build_parser__mutmut_82 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_83'] = x_build_parser__mutmut_83 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_84'] = x_build_parser__mutmut_84 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_85'] = x_build_parser__mutmut_85 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_86'] = x_build_parser__mutmut_86 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_87'] = x_build_parser__mutmut_87 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_88'] = x_build_parser__mutmut_88 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_89'] = x_build_parser__mutmut_89 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_90'] = x_build_parser__mutmut_90 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_91'] = x_build_parser__mutmut_91 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_92'] = x_build_parser__mutmut_92 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_93'] = x_build_parser__mutmut_93 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_94'] = x_build_parser__mutmut_94 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_95'] = x_build_parser__mutmut_95 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_96'] = x_build_parser__mutmut_96 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_97'] = x_build_parser__mutmut_97 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_98'] = x_build_parser__mutmut_98 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_99'] = x_build_parser__mutmut_99 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_100'] = x_build_parser__mutmut_100 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_101'] = x_build_parser__mutmut_101 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_102'] = x_build_parser__mutmut_102 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_103'] = x_build_parser__mutmut_103 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_104'] = x_build_parser__mutmut_104 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_105'] = x_build_parser__mutmut_105 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_106'] = x_build_parser__mutmut_106 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_107'] = x_build_parser__mutmut_107 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_108'] = x_build_parser__mutmut_108 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_109'] = x_build_parser__mutmut_109 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_110'] = x_build_parser__mutmut_110 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_111'] = x_build_parser__mutmut_111 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_112'] = x_build_parser__mutmut_112 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_113'] = x_build_parser__mutmut_113 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_114'] = x_build_parser__mutmut_114 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_115'] = x_build_parser__mutmut_115 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_116'] = x_build_parser__mutmut_116 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_117'] = x_build_parser__mutmut_117 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_118'] = x_build_parser__mutmut_118 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_119'] = x_build_parser__mutmut_119 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_120'] = x_build_parser__mutmut_120 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_121'] = x_build_parser__mutmut_121 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_122'] = x_build_parser__mutmut_122 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_123'] = x_build_parser__mutmut_123 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_124'] = x_build_parser__mutmut_124 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_125'] = x_build_parser__mutmut_125 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_126'] = x_build_parser__mutmut_126 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_127'] = x_build_parser__mutmut_127 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_128'] = x_build_parser__mutmut_128 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_129'] = x_build_parser__mutmut_129 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_130'] = x_build_parser__mutmut_130 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_131'] = x_build_parser__mutmut_131 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_132'] = x_build_parser__mutmut_132 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_133'] = x_build_parser__mutmut_133 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_134'] = x_build_parser__mutmut_134 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_135'] = x_build_parser__mutmut_135 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_136'] = x_build_parser__mutmut_136 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_137'] = x_build_parser__mutmut_137 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_138'] = x_build_parser__mutmut_138 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_139'] = x_build_parser__mutmut_139 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_140'] = x_build_parser__mutmut_140 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_141'] = x_build_parser__mutmut_141 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_142'] = x_build_parser__mutmut_142 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_143'] = x_build_parser__mutmut_143 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_144'] = x_build_parser__mutmut_144 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_145'] = x_build_parser__mutmut_145 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_146'] = x_build_parser__mutmut_146 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_147'] = x_build_parser__mutmut_147 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_148'] = x_build_parser__mutmut_148 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_149'] = x_build_parser__mutmut_149 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_150'] = x_build_parser__mutmut_150 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_151'] = x_build_parser__mutmut_151 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_152'] = x_build_parser__mutmut_152 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_153'] = x_build_parser__mutmut_153 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_154'] = x_build_parser__mutmut_154 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_155'] = x_build_parser__mutmut_155 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_156'] = x_build_parser__mutmut_156 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_157'] = x_build_parser__mutmut_157 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_158'] = x_build_parser__mutmut_158 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_159'] = x_build_parser__mutmut_159 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_160'] = x_build_parser__mutmut_160 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_161'] = x_build_parser__mutmut_161 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_162'] = x_build_parser__mutmut_162 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_163'] = x_build_parser__mutmut_163 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_164'] = x_build_parser__mutmut_164 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_165'] = x_build_parser__mutmut_165 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_166'] = x_build_parser__mutmut_166 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_167'] = x_build_parser__mutmut_167 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_168'] = x_build_parser__mutmut_168 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_169'] = x_build_parser__mutmut_169 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_170'] = x_build_parser__mutmut_170 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_171'] = x_build_parser__mutmut_171 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_172'] = x_build_parser__mutmut_172 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_173'] = x_build_parser__mutmut_173 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_174'] = x_build_parser__mutmut_174 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_175'] = x_build_parser__mutmut_175 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_176'] = x_build_parser__mutmut_176 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_177'] = x_build_parser__mutmut_177 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_178'] = x_build_parser__mutmut_178 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_179'] = x_build_parser__mutmut_179 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_180'] = x_build_parser__mutmut_180 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_181'] = x_build_parser__mutmut_181 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_182'] = x_build_parser__mutmut_182 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_183'] = x_build_parser__mutmut_183 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_184'] = x_build_parser__mutmut_184 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_185'] = x_build_parser__mutmut_185 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_186'] = x_build_parser__mutmut_186 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_187'] = x_build_parser__mutmut_187 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_188'] = x_build_parser__mutmut_188 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_189'] = x_build_parser__mutmut_189 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_190'] = x_build_parser__mutmut_190 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_191'] = x_build_parser__mutmut_191 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_192'] = x_build_parser__mutmut_192 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_193'] = x_build_parser__mutmut_193 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_194'] = x_build_parser__mutmut_194 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_195'] = x_build_parser__mutmut_195 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_196'] = x_build_parser__mutmut_196 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_197'] = x_build_parser__mutmut_197 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_198'] = x_build_parser__mutmut_198 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_199'] = x_build_parser__mutmut_199 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_200'] = x_build_parser__mutmut_200 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_201'] = x_build_parser__mutmut_201 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_202'] = x_build_parser__mutmut_202 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_203'] = x_build_parser__mutmut_203 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_204'] = x_build_parser__mutmut_204 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_205'] = x_build_parser__mutmut_205 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_206'] = x_build_parser__mutmut_206 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_207'] = x_build_parser__mutmut_207 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_208'] = x_build_parser__mutmut_208 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_209'] = x_build_parser__mutmut_209 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_210'] = x_build_parser__mutmut_210 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_211'] = x_build_parser__mutmut_211 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_212'] = x_build_parser__mutmut_212 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_213'] = x_build_parser__mutmut_213 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_214'] = x_build_parser__mutmut_214 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_215'] = x_build_parser__mutmut_215 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_216'] = x_build_parser__mutmut_216 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_217'] = x_build_parser__mutmut_217 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_218'] = x_build_parser__mutmut_218 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_219'] = x_build_parser__mutmut_219 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_220'] = x_build_parser__mutmut_220 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_221'] = x_build_parser__mutmut_221 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_222'] = x_build_parser__mutmut_222 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_223'] = x_build_parser__mutmut_223 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_224'] = x_build_parser__mutmut_224 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_225'] = x_build_parser__mutmut_225 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_226'] = x_build_parser__mutmut_226 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_227'] = x_build_parser__mutmut_227 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_228'] = x_build_parser__mutmut_228 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_229'] = x_build_parser__mutmut_229 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_230'] = x_build_parser__mutmut_230 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_231'] = x_build_parser__mutmut_231 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_232'] = x_build_parser__mutmut_232 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_233'] = x_build_parser__mutmut_233 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_234'] = x_build_parser__mutmut_234 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_235'] = x_build_parser__mutmut_235 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_236'] = x_build_parser__mutmut_236 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_237'] = x_build_parser__mutmut_237 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_238'] = x_build_parser__mutmut_238 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_239'] = x_build_parser__mutmut_239 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_240'] = x_build_parser__mutmut_240 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_241'] = x_build_parser__mutmut_241 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_242'] = x_build_parser__mutmut_242 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_243'] = x_build_parser__mutmut_243 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_244'] = x_build_parser__mutmut_244 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_245'] = x_build_parser__mutmut_245 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_246'] = x_build_parser__mutmut_246 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_247'] = x_build_parser__mutmut_247 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_248'] = x_build_parser__mutmut_248 # type: ignore # mutmut generated
mutants_x_build_parser__mutmut['x_build_parser__mutmut_249'] = x_build_parser__mutmut_249 # type: ignore # mutmut generated
mutants_x_main__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_main__mutmut)
def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(f"astack: {exc}", file=sys.stderr)
        return EXIT_ERROR


def x_main__mutmut_orig(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(f"astack: {exc}", file=sys.stderr)
        return EXIT_ERROR


def x_main__mutmut_1(argv: Sequence[str] | None = None) -> int:
    args = None
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(f"astack: {exc}", file=sys.stderr)
        return EXIT_ERROR


def x_main__mutmut_2(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(None)
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(f"astack: {exc}", file=sys.stderr)
        return EXIT_ERROR


def x_main__mutmut_3(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(None)
    except AstackError as exc:
        print(f"astack: {exc}", file=sys.stderr)
        return EXIT_ERROR


def x_main__mutmut_4(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(None))
    except AstackError as exc:
        print(f"astack: {exc}", file=sys.stderr)
        return EXIT_ERROR


def x_main__mutmut_5(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(None, file=sys.stderr)
        return EXIT_ERROR


def x_main__mutmut_6(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(f"astack: {exc}", file=None)
        return EXIT_ERROR


def x_main__mutmut_7(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(file=sys.stderr)
        return EXIT_ERROR


def x_main__mutmut_8(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(f"astack: {exc}", )
        return EXIT_ERROR

mutants_x_main__mutmut['_mutmut_orig'] = x_main__mutmut_orig # type: ignore # mutmut generated
mutants_x_main__mutmut['x_main__mutmut_1'] = x_main__mutmut_1 # type: ignore # mutmut generated
mutants_x_main__mutmut['x_main__mutmut_2'] = x_main__mutmut_2 # type: ignore # mutmut generated
mutants_x_main__mutmut['x_main__mutmut_3'] = x_main__mutmut_3 # type: ignore # mutmut generated
mutants_x_main__mutmut['x_main__mutmut_4'] = x_main__mutmut_4 # type: ignore # mutmut generated
mutants_x_main__mutmut['x_main__mutmut_5'] = x_main__mutmut_5 # type: ignore # mutmut generated
mutants_x_main__mutmut['x_main__mutmut_6'] = x_main__mutmut_6 # type: ignore # mutmut generated
mutants_x_main__mutmut['x_main__mutmut_7'] = x_main__mutmut_7 # type: ignore # mutmut generated
mutants_x_main__mutmut['x_main__mutmut_8'] = x_main__mutmut_8 # type: ignore # mutmut generated


if __name__ == "__main__":
    raise SystemExit(main())
