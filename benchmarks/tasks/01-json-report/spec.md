# Task: JSON report format

Add a JSON output format to the `shadowdiff report` command.

## Requirements

1. `shadowdiff report --format json` outputs a JSON object to stdout.
2. The JSON object has keys: `run_id`, `session`, `target`, `verdict` ("pass" or "fail"),
   `summary` (object with `replayed`, `passed`, `failed`, `breaking_count`, `warning_count`,
   `duration`), `breaking` (list), `warnings` (list), `errors` (dict), `endpoints` (dict).
3. Each item in `breaking` and `warnings` has: `endpoint`, `path`, `kind`, `detail`, `count`,
   `example_url`, `example_old`, `example_new`.
4. The `render()` function in `report.py` must accept `"json"` as a format.
5. The JSON is valid, compact (no pretty-print by default), and uses `json.dumps`.

## Files to modify

- `shadowdiff/report.py`
- `shadowdiff/cli.py` (the report command's `--format` choice list)

## Acceptance criteria

- `render(report, "json")` returns a valid JSON string.
- The JSON round-trips: `json.loads(render(report, "json"))` matches the report data.
- Unknown format still raises `ValueError`.
