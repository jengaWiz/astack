from __future__ import annotations

from collections.abc import Callable
from typing import cast

import pytest
from astack.math import add


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (2, 3, 5),
        (-1, 1, 0),
        (0, 0, 0),
    ],
)
def test_add_returns_sum(a: int, b: int, expected: int) -> None:
    assert add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("2", 3),
        (2, "3"),
        (2.0, 3),
        (2, 3.0),
        (None, 3),
        (2, None),
    ],
)
def test_add_rejects_non_integer_arguments(a: object, b: object) -> None:
    call_add = cast(Callable[[object, object], int], add)
    with pytest.raises(TypeError):
        call_add(a, b)
