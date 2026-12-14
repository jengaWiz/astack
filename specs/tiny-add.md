# Tiny spec: add function

## Feature
A module `src/astack/math.py` that exposes an `add(a: int, b: int) -> int` function.

## Acceptance criteria
1. `add(2, 3)` returns `5`.
2. `add(-1, 1)` returns `0`.
3. `add(0, 0)` returns `0`.
4. Passing non-integer arguments raises `TypeError`.
