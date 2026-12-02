from __future__ import annotations

from collections import Counter
from functools import reduce
from typing import Any

import pytest

INPUT = "input_day1.txt"

EXPECTED_RESULT = 193050
TEST_INPUT = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def solution(raw_input: str) -> int:
    container_ids = Counter(list(raw_input.splitlines()))

    return reduce(
        lambda acc, num: acc * int(num[0]),
        container_ids.most_common()[-3:],
        initial=1,
    )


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
