# Task: Configurable breaking kinds

Allow `shadowdiff.yaml` to mark `value_changed` as a breaking change.

## Requirements

1. Add an optional `breaking_kinds` list to `shadowdiff.yaml`. When present, only diffs whose
   kind is in this list are treated as breaking. When absent, the default set
   (`type_changed`, `field_removed`, `status_changed`) applies.
2. Add a `breaking_kinds` field to `Config` (default: `None`, meaning use the built-in set).
3. Update `Difference.breaking` to consult the config's breaking_kinds when available.
4. Validate that every entry in `breaking_kinds` is a known diff kind.

## Files to modify

- `shadowdiff/config.py` — add `breaking_kinds` field, validate in `load_config`
- `shadowdiff/diff.py` — make `Difference.breaking` or `compare` honour the config

## Acceptance criteria

- Default behaviour unchanged when `breaking_kinds` is absent from config.
- `breaking_kinds: [value_changed, type_changed]` makes value_changed breaking and
  field_removed non-breaking.
- Invalid kind names raise `ConfigError`.
