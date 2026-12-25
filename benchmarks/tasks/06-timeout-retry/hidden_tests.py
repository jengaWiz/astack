"""Hidden tests for timeout retry task."""

import asyncio
from unittest.mock import AsyncMock, patch

import httpx
import pytest

from shadowdiff.replay import replay_exchanges
from shadowdiff.store import Exchange


def _exchange(path: str = "/test") -> Exchange:
    return Exchange(
        id=1,
        session="test",
        method="GET",
        path=path,
        query="",
        req_headers={},
        req_body=b"",
        status=200,
        resp_headers={},
        resp_body=b"ok",
        latency_ms=1.0,
        recorded_at=0.0,
    )


class _TimeoutThenOk(httpx.AsyncBaseTransport):
    """First N calls raise TimeoutException, then succeed."""

    def __init__(self, fail_count: int = 1) -> None:
        self._fail_count = fail_count
        self._calls = 0

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        self._calls += 1
        if self._calls <= self._fail_count:
            raise httpx.TimeoutException("timed out")
        return httpx.Response(200, content=b'{"ok": true}')


class _AlwaysTimeout(httpx.AsyncBaseTransport):
    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        raise httpx.TimeoutException("timed out")


class _ConnectionError(httpx.AsyncBaseTransport):
    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("refused")


class TestTimeoutRetry:
    def test_no_retry_default(self) -> None:
        transport = _AlwaysTimeout()
        results = asyncio.run(
            replay_exchanges([_exchange()], "http://test", concurrency=1, transport=transport)
        )
        assert len(results) == 1
        assert results[0].error is not None
        assert "timeout" in results[0].error.lower()

    def test_retry_succeeds_after_one_timeout(self) -> None:
        transport = _TimeoutThenOk(fail_count=1)
        results = asyncio.run(
            replay_exchanges(
                [_exchange()], "http://test", concurrency=1, transport=transport, retries=2
            )
        )
        assert len(results) == 1
        assert results[0].error is None
        assert results[0].status == 200

    def test_retry_exhausted(self) -> None:
        transport = _AlwaysTimeout()
        results = asyncio.run(
            replay_exchanges(
                [_exchange()], "http://test", concurrency=1, transport=transport, retries=2
            )
        )
        assert len(results) == 1
        assert results[0].error is not None
        assert "2" in results[0].error or "retries" in results[0].error.lower()

    def test_connection_error_not_retried(self) -> None:
        transport = _ConnectionError()
        # Even with retries, connection errors should not be retried
        results = asyncio.run(
            replay_exchanges(
                [_exchange()], "http://test", concurrency=1, transport=transport, retries=3
            )
        )
        assert len(results) == 1
        assert results[0].error is not None
        assert "ConnectError" in results[0].error

    def test_latency_includes_retry_time(self) -> None:
        transport = _TimeoutThenOk(fail_count=1)
        results = asyncio.run(
            replay_exchanges(
                [_exchange()], "http://test", concurrency=1, transport=transport, retries=1
            )
        )
        assert results[0].latency_ms is not None
        assert results[0].latency_ms > 0
