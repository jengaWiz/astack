"""Hidden tests for session deletion task."""

import time

import pytest

from shadowdiff.store import Exchange, Store


@pytest.fixture()
def populated_store(tmp_path: object) -> Store:
    store = Store(str(tmp_path) + "/test.db")  # type: ignore[arg-type]
    exchanges_a = [
        Exchange(
            session="alpha",
            method="GET",
            path="/health",
            query="",
            req_headers={},
            req_body=b"",
            status=200,
            resp_headers={},
            resp_body=b'{"ok":true}',
            latency_ms=1.0,
            recorded_at=time.time(),
        )
        for _ in range(5)
    ]
    exchanges_b = [
        Exchange(
            session="beta",
            method="GET",
            path="/items",
            query="",
            req_headers={},
            req_body=b"",
            status=200,
            resp_headers={},
            resp_body=b'{"items":[]}',
            latency_ms=2.0,
            recorded_at=time.time(),
        )
        for _ in range(3)
    ]
    store.add_exchanges(exchanges_a)
    store.add_exchanges(exchanges_b)
    return store


class TestDeleteSession:
    def test_delete_returns_count(self, populated_store: Store) -> None:
        count = populated_store.delete_session("alpha")
        assert count == 5

    def test_delete_removes_from_sessions_list(self, populated_store: Store) -> None:
        populated_store.delete_session("alpha")
        names = [s["session"] for s in populated_store.sessions()]
        assert "alpha" not in names

    def test_delete_preserves_other_sessions(self, populated_store: Store) -> None:
        populated_store.delete_session("alpha")
        beta = populated_store.exchanges("beta")
        assert len(beta) == 3

    def test_delete_nonexistent_returns_zero_or_raises(self, populated_store: Store) -> None:
        result = populated_store.delete_session("nonexistent")
        # Either returns 0 or raises — both acceptable
        if result is not None:
            assert result == 0

    def test_delete_cascades_to_runs(self, populated_store: Store) -> None:
        run_id = populated_store.create_run("alpha", "http://localhost", 1, total=5)
        populated_store.finish_run(run_id, "done", done=5, passed=5, failed=0)
        populated_store.delete_session("alpha")
        assert populated_store.run(run_id) is None

    def test_delete_cascades_to_results(self, populated_store: Store) -> None:
        from shadowdiff.store import Result

        run_id = populated_store.create_run("alpha", "http://localhost", 1, total=5)
        exs = populated_store.exchanges("alpha")
        results = [
            Result(exchange_id=ex.id, status=200, resp_body=b"ok", latency_ms=1.0)
            for ex in exs
            if ex.id is not None
        ]
        populated_store.add_results(run_id, results)
        populated_store.delete_session("alpha")
        remaining = populated_store.results(run_id)
        assert len(remaining) == 0

    def test_double_delete(self, populated_store: Store) -> None:
        populated_store.delete_session("alpha")
        count = populated_store.delete_session("alpha")
        if count is not None:
            assert count == 0
