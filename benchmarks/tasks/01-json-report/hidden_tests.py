"""Hidden tests for JSON report format task."""

import json

import pytest

from shadowdiff.report import Report, DiffGroup, EndpointStats, Run, render


@pytest.fixture()
def sample_run() -> Run:
    return Run(
        id=1,
        session="demo",
        target="http://localhost:8002",
        concurrency=20,
        status="done",
        total=100,
        done=100,
        passed=90,
        failed=10,
        started_at=1700000000.0,
        finished_at=1700000002.5,
    )


@pytest.fixture()
def report_with_diffs(sample_run: Run) -> Report:
    return Report(
        run=sample_run,
        breaking=[
            DiffGroup(
                endpoint="GET /products/{id}",
                path="$.price",
                kind="type_changed",
                breaking=True,
                detail="type changed number → string",
                count=10,
                example_url="/products/42",
                example_old=12.5,
                example_new="12.5",
            ),
        ],
        warnings=[
            DiffGroup(
                endpoint="GET /products/{id}",
                path="$.available",
                kind="field_added",
                breaking=False,
                detail="field added",
                count=10,
                example_url="/products/42",
                example_old=None,
                example_new=True,
            ),
        ],
        errors={"timeout after 10s": 3},
        endpoints={
            "GET /products/{id}": EndpointStats(requests=50, passed=40, failed=10),
            "GET /health": EndpointStats(requests=50, passed=50, failed=0),
        },
    )


@pytest.fixture()
def empty_report(sample_run: Run) -> Report:
    sample_run.failed = 0
    sample_run.passed = 100
    return Report(run=sample_run)


class TestJsonFormat:
    def test_render_json_is_valid(self, report_with_diffs: Report) -> None:
        output = render(report_with_diffs, "json")
        data = json.loads(output)
        assert isinstance(data, dict)

    def test_verdict_fail(self, report_with_diffs: Report) -> None:
        data = json.loads(render(report_with_diffs, "json"))
        assert data["verdict"] == "fail"

    def test_verdict_pass(self, empty_report: Report) -> None:
        data = json.loads(render(empty_report, "json"))
        assert data["verdict"] == "pass"

    def test_run_metadata(self, report_with_diffs: Report) -> None:
        data = json.loads(render(report_with_diffs, "json"))
        assert data["run_id"] == 1
        assert data["session"] == "demo"
        assert data["target"] == "http://localhost:8002"

    def test_summary_fields(self, report_with_diffs: Report) -> None:
        data = json.loads(render(report_with_diffs, "json"))
        s = data["summary"]
        assert s["replayed"] == 100
        assert s["passed"] == 90
        assert s["failed"] == 10
        assert s["breaking_count"] == 1
        assert s["warning_count"] == 1
        assert isinstance(s["duration"], float)

    def test_breaking_list(self, report_with_diffs: Report) -> None:
        data = json.loads(render(report_with_diffs, "json"))
        assert len(data["breaking"]) == 1
        b = data["breaking"][0]
        assert b["endpoint"] == "GET /products/{id}"
        assert b["path"] == "$.price"
        assert b["kind"] == "type_changed"
        assert b["count"] == 10

    def test_warnings_list(self, report_with_diffs: Report) -> None:
        data = json.loads(render(report_with_diffs, "json"))
        assert len(data["warnings"]) == 1

    def test_errors_dict(self, report_with_diffs: Report) -> None:
        data = json.loads(render(report_with_diffs, "json"))
        assert data["errors"]["timeout after 10s"] == 3

    def test_endpoints_dict(self, report_with_diffs: Report) -> None:
        data = json.loads(render(report_with_diffs, "json"))
        ep = data["endpoints"]
        assert "GET /products/{id}" in ep
        assert ep["GET /products/{id}"]["failed"] == 10

    def test_empty_report_json(self, empty_report: Report) -> None:
        data = json.loads(render(empty_report, "json"))
        assert data["breaking"] == []
        assert data["warnings"] == []
        assert data["errors"] == {}

    def test_compact_output(self, report_with_diffs: Report) -> None:
        output = render(report_with_diffs, "json")
        assert "\n" not in output.strip()

    def test_unknown_format_still_raises(self, report_with_diffs: Report) -> None:
        with pytest.raises(ValueError, match="unknown report format"):
            render(report_with_diffs, "yaml")
