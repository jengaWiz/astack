"""Hidden tests for configurable breaking kinds task."""

import pytest

from shadowdiff.config import Config, ConfigError, load_config
from shadowdiff.diff import (
    BREAKING_KINDS,
    VALUE_CHANGED,
    TYPE_CHANGED,
    FIELD_REMOVED,
    FIELD_ADDED,
    STATUS_CHANGED,
    Difference,
    compare,
)


class TestBreakingConfig:
    def test_default_breaking_kinds_unchanged(self) -> None:
        config = Config()
        assert config.breaking_kinds is None or set(config.breaking_kinds) == BREAKING_KINDS

    def test_value_changed_not_breaking_by_default(self) -> None:
        config = Config()
        diffs = compare(200, b'{"x": 1}', 200, b'{"x": 2}', config)
        assert len(diffs) == 1
        assert not diffs[0].breaking

    def test_value_changed_breaking_when_configured(self) -> None:
        config = Config(breaking_kinds=frozenset({VALUE_CHANGED, TYPE_CHANGED}))
        diffs = compare(200, b'{"x": 1}', 200, b'{"x": 2}', config)
        assert len(diffs) == 1
        assert diffs[0].breaking

    def test_field_removed_not_breaking_when_excluded(self) -> None:
        config = Config(breaking_kinds=frozenset({VALUE_CHANGED}))
        diffs = compare(200, b'{"x": 1, "y": 2}', 200, b'{"x": 1}', config)
        removed = [d for d in diffs if d.kind == FIELD_REMOVED]
        assert len(removed) == 1
        assert not removed[0].breaking

    def test_all_kinds_breaking(self) -> None:
        all_kinds = frozenset({VALUE_CHANGED, TYPE_CHANGED, FIELD_REMOVED, FIELD_ADDED, STATUS_CHANGED})
        config = Config(breaking_kinds=all_kinds)
        diffs = compare(200, b'{"x": 1}', 200, b'{"x": 1, "new_field": true}', config)
        added = [d for d in diffs if d.kind == FIELD_ADDED]
        assert len(added) == 1
        assert added[0].breaking

    def test_invalid_kind_raises(self, tmp_path: object) -> None:
        p = tmp_path / "test.yaml"  # type: ignore[operator]
        p.write_text("breaking_kinds: [invalid_kind]\n")
        with pytest.raises(ConfigError):
            load_config(str(p))

    def test_empty_breaking_kinds(self) -> None:
        config = Config(breaking_kinds=frozenset())
        diffs = compare(200, b'{"x": 1}', 200, b'{"x": "1"}', config)
        assert all(not d.breaking for d in diffs)
