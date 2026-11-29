from __future__ import annotations

from typing import Any

import pytest

INPUT = "input_day{day}.txt"

EXPECTED_RESULT = 0
TEST_INPUT = """\
"""


def solution(raw_input: str) -> int:
    for _line in raw_input.splitlines():
        pass

    return len(raw_input)


def main() -> int:
    with open(INPUT) as f:
        raw_input = f.read()

    print(solution(raw_input))

    return 0


@pytest.mark.parametrize(  # type: ignore [untyped-decorator]
    "test_input, expected_result",
    [
        (TEST_INPUT, EXPECTED_RESULT),
    ],
)
def test_solution(test_input: Any, expected_result: Any) -> None:
    assert solution(test_input) == expected_result


if __name__ == "__main__":
    raise SystemExit(main())
