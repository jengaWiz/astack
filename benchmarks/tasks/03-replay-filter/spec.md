# Task: Replay endpoint filter

Add a `--filter` option to `shadowdiff replay` that selects only exchanges whose path matches
a glob pattern.

## Requirements

1. `shadowdiff replay --filter "/products/*"` replays only exchanges whose path starts with
   `/products/`.
2. The filter uses `fnmatch.fnmatch` against the exchange path.
3. If no exchanges match the filter, exit with code 1 and print a message.
4. The filter is applied before replay, not after (don't replay then discard).
5. Add a `filter_pattern` parameter to `run_replay()` in `replay.py`.

## Files to modify

- `shadowdiff/replay.py` — add filtering logic
- `shadowdiff/cli.py` — add `--filter` option to replay command

## Acceptance criteria

- Filtering reduces the number of replayed requests.
- Glob patterns work: `"/products/*"` matches `/products/42` but not `/orders/1`.
- Empty match set produces an error, not a silent empty run.
