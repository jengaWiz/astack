"""Hidden tests for replay endpoint filter task."""

import fnmatch
import time

import pytest

from shadowdiff.store import Exchange, Store


def _make_exchanges(store: Store, session: str) -> None:
    exchanges = []
    for path in ["/health", "/products/1", "/products/2", "/orders/10", "/orders/20"]:
        exchanges.append(
            Exchange(
                session=session,
                method="GET",
                path=path,
                query="",
                req_headers={},
                req_body=b"",
                status=200,
                resp_headers={},
                resp_body=b'{"ok":true}',
                latency_ms=1.0,
                recorded_at=time.time(),
            )
        )
    store.add_exchanges(exchanges)


@pytest.fixture()
def store_with_data(tmp_path: object) -> Store:
    store = Store(str(tmp_path) + "/test.db")  # type: ignore[arg-type]
    _make_exchanges(store, "demo")
    return store


class TestReplayFilter:
    def test_filter_products(self, store_with_data: Store) -> None:
        all_ex = store_with_data.exchanges("demo")
        filtered = [e for e in all_ex if fnmatch.fnmatch(e.path, "/products/*")]
        assert len(filtered) == 2

    def test_filter_orders(self, store_with_data: Store) -> None:
        all_ex = store_with_data.exchanges("demo")
        filtered = [e for e in all_ex if fnmatch.fnmatch(e.path, "/orders/*")]
        assert len(filtered) == 2

    def test_filter_health_exact(self, store_with_data: Store) -> None:
        all_ex = store_with_data.exchanges("demo")
        filtered = [e for e in all_ex if fnmatch.fnmatch(e.path, "/health")]
        assert len(filtered) == 1

    def test_filter_star_matches_all(self, store_with_data: Store) -> None:
        all_ex = store_with_data.exchanges("demo")
        filtered = [e for e in all_ex if fnmatch.fnmatch(e.path, "*")]
        assert len(filtered) == 5

    def test_filter_no_match(self, store_with_data: Store) -> None:
        all_ex = store_with_data.exchanges("demo")
        filtered = [e for e in all_ex if fnmatch.fnmatch(e.path, "/users/*")]
        assert len(filtered) == 0

    def test_run_replay_with_filter(self, store_with_data: Store) -> None:
        """run_replay should accept filter_pattern and reduce replayed count."""
        from shadowdiff.replay import run_replay
        from shadowdiff.config import Config
        import inspect

        sig = inspect.signature(run_replay)
        assert "filter_pattern" in sig.parameters, (
            "run_replay must accept a filter_pattern parameter"
        )
