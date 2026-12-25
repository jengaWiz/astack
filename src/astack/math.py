"""Tiny add function from the smoke-test spec."""

from __future__ import annotations


def add(a: int, b: int) -> int:
    for name, val in [("a", a), ("b", b)]:
        if type(val) is not int:  # noqa: E721
            raise TypeError(f"expected int for {name}, got {type(val).__name__}")
    return a + b
