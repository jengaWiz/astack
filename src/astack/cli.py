"""Command-line entry point for astack."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from astack import lockfile
from astack.agents import DEFAULT_TIMEOUT_SECONDS
from astack.benchmark import benchmark, render_comparison
from astack.build import build
from astack.config import load_config
from astack.errors import AstackError
from astack.mutate import DEFAULT_THRESHOLD, mutate
from astack.review import review
from astack.run import run
from astack.write_tests import write_tests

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


def _cmd_build(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = build(args.spec, root, config, args.timeout)
    print(f"Builder '{result.agent}' finished. {len(result.files_changed)} file(s) changed.")
    for path in result.files_changed:
        print(f"  {path}")
    print(f"Tests: {result.tests_passed}/{result.tests_total} passed.")
    return EXIT_OK


def _cmd_write_tests(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = write_tests(args.spec, root, config, args.tests_dir, args.timeout)
    print(f"Test writer '{result.agent}' added {len(result.new_tests)} failing test file(s):")
    for path in result.new_tests:
        print(f"  {path}")
    print(f"Locked in {result.lock.relative_to(root).as_posix()}")
    return EXIT_OK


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


def _cmd_mutate(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = mutate(root, threshold=args.threshold, timeout=args.timeout)
    print(f"Mutation score: {result.score}% ({result.killed}/{result.total} killed)")
    if result.survivors:
        print(f"Surviving mutants ({result.survived}):")
        for s in result.survivors[:20]:
            print(f"  {s}")
        if result.survived > 20:
            print(f"  ... and {result.survived - 20} more")
    if not result.passed:
        print(
            f"FAIL: mutation score {result.score}% is below threshold {result.threshold}%",
            file=sys.stderr,
        )
        return EXIT_VIOLATION
    return EXIT_OK


def _cmd_benchmark(args: argparse.Namespace) -> int:
    root: Path = args.root
    result = benchmark(root, args.repo, args.ref)
    md = render_comparison(result)
    print(md)
    output = root / ".astack" / "benchmark.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result.to_dict(), indent=2))
    print(f"Full results written to {output.relative_to(root).as_posix()}")
    return EXIT_OK


def _cmd_run(args: argparse.Namespace) -> int:
    root: Path = args.root
    config = load_config(root)
    result = run(args.spec, root, config, args.tests_dir, args.base, args.timeout)
    print(f"Pipeline complete for {args.spec.name}:")
    print(f"  Tests written: {len(result.write_tests.new_tests)} file(s)")
    print(f"  Build: {result.build.tests_passed}/{result.build.tests_total} tests passed")
    print(f"  Review: {result.review.output_path.relative_to(root).as_posix()}")
    return EXIT_OK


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

    mut = sub.add_parser("mutate", help="run mutation testing and enforce a score threshold")
    mut.add_argument(
        "--threshold",
        type=float,
        default=DEFAULT_THRESHOLD,
        help=f"minimum mutation score percent (default: {DEFAULT_THRESHOLD})",
    )
    mut.add_argument("--timeout", type=int, default=600, help="mutmut timeout in seconds")
    mut.set_defaults(handler=_cmd_mutate)

    bench = sub.add_parser("benchmark", help="compare plain-agent vs astack pipeline on tasks")
    bench.add_argument("repo", help="git URL of the target repository")
    bench.add_argument(
        "--ref", default="benchmark-v0", help="git ref to clone (default: benchmark-v0)"
    )
    bench.set_defaults(handler=_cmd_benchmark)

    run_cmd = sub.add_parser("run", help="run the full pipeline: write-tests → build → review")
    run_cmd.add_argument("spec", type=Path, help="spec file with acceptance criteria")
    run_cmd.add_argument("--tests-dir", default="tests", help="where new tests go")
    run_cmd.add_argument("--base", default="main", help="base branch for git diff (default: main)")
    run_cmd.add_argument(
        "--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS, help="agent timeout in seconds"
    )
    run_cmd.set_defaults(handler=_cmd_run)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.handler(args))
    except AstackError as exc:
        print(f"astack: {exc}", file=sys.stderr)
        return EXIT_ERROR


if __name__ == "__main__":
    raise SystemExit(main())
