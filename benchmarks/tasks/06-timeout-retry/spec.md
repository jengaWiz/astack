# Task: Timeout retry

Add a `--retries` flag to `shadowdiff replay` that retries timed-out requests.

## Requirements

1. `shadowdiff replay --retries 2` retries each request up to 2 times on timeout.
2. Only timeout errors are retried, not HTTP errors or connection refused.
3. Add a `retries` parameter (default 0) to `replay_exchanges()` in `replay.py`.
4. Each retry reuses the same concurrency slot (semaphore).
5. The final latency_ms is the total time across all attempts.
6. If all retries fail, the error message should include the retry count.

## Files to modify

- `shadowdiff/replay.py` — add retry logic to `replay_exchanges()`
- `shadowdiff/cli.py` — add `--retries` option to replay command

## Acceptance criteria

- With `--retries 0`, behaviour is unchanged.
- Timeouts are retried up to N times.
- Non-timeout errors are not retried.
- Error message on exhausted retries says "timeout after Xs (N retries)".
