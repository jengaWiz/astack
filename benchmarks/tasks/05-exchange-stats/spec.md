# Task: Exchange statistics command

Add a `shadowdiff stats` command that shows per-session and overall statistics.

## Requirements

1. `shadowdiff stats` prints a table with one row per session: session name, exchange count,
   first recorded timestamp, last recorded timestamp, number of replay runs.
2. Add a `session_stats()` method to `Store` that returns this data.
3. At the bottom, print a total row with the grand total of exchanges and runs.
4. If the database is empty, print "No sessions recorded." and exit 0.
5. Timestamps are formatted as ISO 8601 (YYYY-MM-DD HH:MM:SS UTC).

## Files to modify

- `shadowdiff/store.py` — add `session_stats()` method
- `shadowdiff/cli.py` — add `stats` command

## Acceptance criteria

- `session_stats()` returns accurate counts per session.
- Run counts reflect only completed runs (status = "done").
- Empty database returns empty list, CLI handles gracefully.
