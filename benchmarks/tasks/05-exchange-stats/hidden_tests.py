"""Hidden tests for exchange statistics task."""

import time

import pytest

from shadowdiff.store import Exchange, Store


def _seed(store: Store) -> None:
    for session, count in [("alpha", 10), ("beta", 5)]:
        exchanges = [
            Exchange(
                session=session,
                method="GET",
                path="/test",
                query="",
                req_headers={},
                req_body=b"",
                status=200,
                resp_headers={},
                resp_body=b"ok",
                latency_ms=1.0,
                recorded_at=time.time(),
            )
            for _ in range(count)
        ]
        store.add_exchanges(exchanges)


@pytest.fixture()
def seeded_store(tmp_path: object) -> Store:
    store = Store(str(tmp_path) + "/test.db")  # type: ignore[arg-type]
    _seed(store)
    return store


@pytest.fixture()
def empty_store(tmp_path: object) -> Store:
    return Store(str(tmp_path) + "/empty.db")  # type: ignore[arg-type]


class TestSessionStats:
    def test_returns_all_sessions(self, seeded_store: Store) -> None:
        stats = seeded_store.session_stats()
        names = {s["session"] for s in stats}
        assert names == {"alpha", "beta"}

    def test_exchange_counts(self, seeded_store: Store) -> None:
        stats = seeded_store.session_stats()
        by_name = {s["session"]: s for s in stats}
        assert by_name["alpha"]["exchanges"] == 10
        assert by_name["beta"]["exchanges"] == 5

    def test_run_count_completed_only(self, seeded_store: Store) -> None:
        run1 = seeded_store.create_run("alpha", "http://localhost", 1, total=10)
        seeded_store.finish_run(run1, "done", done=10, passed=10, failed=0)
        run2 = seeded_store.create_run("alpha", "http://localhost", 1, total=10)
        seeded_store.finish_run(run2, "failed", done=0, passed=0, failed=0)

        stats = seeded_store.session_stats()
        alpha = next(s for s in stats if s["session"] == "alpha")
        assert alpha["runs"] == 1

    def test_empty_db(self, empty_store: Store) -> None:
        stats = empty_store.session_stats()
        assert stats == []

    def test_timestamps_present(self, seeded_store: Store) -> None:
        stats = seeded_store.session_stats()
        for s in stats:
            assert "first_seen" in s
            assert "last_seen" in s
            assert isinstance(s["first_seen"], float)
