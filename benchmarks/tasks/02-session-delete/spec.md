# Task: Session deletion

Add a `delete-session` command to shadowdiff that removes all recorded exchanges for a session.

## Requirements

1. `shadowdiff delete-session <session>` deletes all exchanges for that session from the DB.
2. If the session has associated runs, delete those runs and their results too.
3. If the session does not exist, exit with code 1 and print an error.
4. Print the number of deleted exchanges on success.
5. Add a `delete_session(session: str) -> int` method to `Store` that returns the count of
   deleted exchanges.

## Files to modify

- `shadowdiff/store.py` — add `delete_session` method
- `shadowdiff/cli.py` — add `delete-session` command

## Acceptance criteria

- Deleting a session removes its exchanges, related runs, and results.
- Deleting a nonexistent session raises or returns an indicator so the CLI can exit 1.
- The store's `sessions()` no longer lists the deleted session.
