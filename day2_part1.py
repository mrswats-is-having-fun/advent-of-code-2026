from __future__ import annotations

from typing import Any

import pytest

INPUT = "input_day2.txt"

EXPECTED_RESULT = 11
TEST_INPUT = "roygbv"


TRACK = "oygbvr"


def solution(raw_input: str) -> int:
    distance = 0
    program = raw_input.strip("\n")
    track_next = TRACK[:]

    for instruction in program:
        index = track_next.index(instruction)
        steps = index + 1
        distance += steps
        track_next = track_next[index + 1 :] + track_next[: index + 1]

    return distance


def main() -> int:
    with open(INPUT) as f:
        raw_input = f.read()

    print(solution(raw_input))

    return 0


@pytest.mark.parametrize(  # type: ignore [untyped-decorator]
    "test_input, expected_result",
    [
        (TEST_INPUT, EXPECTED_RESULT),
        ("obbvb", 16),
        ("vvvvvv", 35),
        ("vbgyor", 30),
    ],
)
def test_solution(test_input: Any, expected_result: Any) -> None:
    assert solution(test_input) == expected_result


if __name__ == "__main__":
    raise SystemExit(main())
