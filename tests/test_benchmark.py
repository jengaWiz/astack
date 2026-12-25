"""Tests for the benchmark runner."""

from __future__ import annotations

from pathlib import Path

import pytest

from astack.benchmark import (
    BenchmarkError,
    BenchmarkResult,
    TaskScore,
    _parse_pytest_results,
    discover_tasks,
    render_comparison,
)


@pytest.fixture()
def task_tree(tmp_path: Path) -> Path:
    """Create a minimal benchmarks/tasks/ tree."""
    tasks = tmp_path / "benchmarks" / "tasks"
    t1 = tasks / "01-alpha"
    t1.mkdir(parents=True)
    (t1 / "spec.md").write_text("# Alpha spec\nDo the thing.\n")
    (t1 / "hidden_tests.py").write_text("def test_alpha(): pass\n")

    t2 = tasks / "02-beta"
    t2.mkdir()
    (t2 / "spec.md").write_text("# Beta spec\nDo the other thing.\n")
    (t2 / "hidden_tests.py").write_text("def test_beta(): pass\n")

    # Incomplete task (no hidden_tests) should be skipped
    t3 = tasks / "03-incomplete"
    t3.mkdir()
    (t3 / "spec.md").write_text("# Incomplete\n")

    return tmp_path


class TestDiscoverTasks:
    def test_finds_complete_tasks(self, task_tree: Path) -> None:
        tasks = discover_tasks(task_tree)
        assert len(tasks) == 2
        assert tasks[0].name == "01-alpha"
        assert tasks[1].name == "02-beta"

    def test_loads_spec_text(self, task_tree: Path) -> None:
        tasks = discover_tasks(task_tree)
        assert "Alpha spec" in tasks[0].spec

    def test_skips_incomplete(self, task_tree: Path) -> None:
        tasks = discover_tasks(task_tree)
        names = [t.name for t in tasks]
        assert "03-incomplete" not in names

    def test_raises_on_missing_dir(self, tmp_path: Path) -> None:
        with pytest.raises(BenchmarkError, match="no tasks directory"):
            discover_tasks(tmp_path)

    def test_sorted_order(self, task_tree: Path) -> None:
        tasks = discover_tasks(task_tree)
        assert tasks[0].name < tasks[1].name


class TestParsePytestResults:
    def test_all_passed(self) -> None:
        output = "tests/test_a.py::test_one PASSED\ntests/test_a.py::test_two PASSED\n"
        total, passed = _parse_pytest_results(output)
        assert total == 2
        assert passed == 2

    def test_mixed(self) -> None:
        output = (
            "tests/test_a.py::test_one PASSED\n"
            "tests/test_a.py::test_two FAILED\n"
            "tests/test_a.py::test_three PASSED\n"
        )
        total, passed = _parse_pytest_results(output)
        assert total == 3
        assert passed == 2

    def test_errors_count_as_failures(self) -> None:
        output = "tests/test_a.py::test_one ERROR\n"
        total, passed = _parse_pytest_results(output)
        assert total == 1
        assert passed == 0

    def test_empty_output(self) -> None:
        total, passed = _parse_pytest_results("")
        assert total == 0
        assert passed == 0


class TestTaskScore:
    def test_hidden_test_rate(self) -> None:
        score = TaskScore(task="t", approach="plain", hidden_tests_total=10, hidden_tests_passed=7)
        assert score.hidden_test_rate == pytest.approx(0.7)

    def test_hidden_test_rate_zero_total(self) -> None:
        score = TaskScore(task="t", approach="plain")
        assert score.hidden_test_rate == 0.0


class TestRenderComparison:
    def test_renders_table(self) -> None:
        result = BenchmarkResult(
            repo_url="https://github.com/test/repo",
            repo_ref="v1",
            tasks=["01-alpha"],
            scores=[
                TaskScore(
                    task="01-alpha",
                    approach="plain",
                    hidden_tests_total=10,
                    hidden_tests_passed=6,
                    mutation_score=50.0,
                    semgrep_findings=2,
                    duration_seconds=30.0,
                ),
                TaskScore(
                    task="01-alpha",
                    approach="astack",
                    hidden_tests_total=10,
                    hidden_tests_passed=9,
                    mutation_score=85.0,
                    semgrep_findings=0,
                    duration_seconds=120.0,
                ),
            ],
        )
        md = render_comparison(result)
        assert "| 01-alpha | plain |" in md
        assert "| 01-alpha | astack |" in md
        assert "## Summary" in md
        assert "60.0%" in md
        assert "90.0%" in md

    def test_handles_empty(self) -> None:
        result = BenchmarkResult(repo_url="x", repo_ref="v1", tasks=[], scores=[])
        md = render_comparison(result)
        assert "Benchmark" in md


class TestBenchmarkResult:
    def test_to_dict(self) -> None:
        result = BenchmarkResult(
            repo_url="url",
            repo_ref="ref",
            tasks=["t1"],
            scores=[
                TaskScore(task="t1", approach="plain"),
            ],
        )
        d = result.to_dict()
        assert d["repo_url"] == "url"
        assert len(d["scores"]) == 1
