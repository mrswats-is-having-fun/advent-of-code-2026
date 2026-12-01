#!/usr/bin/env python3
import argparse
import functools
import os
import shutil
from collections.abc import Sequence
from datetime import datetime
from typing import Any

import httpx
from termcolor import colored

TEMPLATE_PATH = "./template.py"


class Error:
    pass


@functools.cache
def get_headers() -> dict[str, str]:
    with open("./.env") as f:
        return {
            "Cookie": f.read().strip(),
            "User-Agent": "gitlab.com/mrswats by @mswats <ferran@jovell.dev>",
        }


def download_input(year: int, day: int) -> None:
    print(f"Dwoloading input for day {day}/{year}")
    response: httpx.Response = httpx.get(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers=get_headers(),
    )
    response.raise_for_status()

    with open(f"input_day{day}.txt", "w") as f:
        f.write(response.content.decode())


def generate_part(template_path: str, day: int) -> Error | None:
    part1_path = f"day{day}_part1.py"
    part2_path = f"day{day}_part2.py"

    if os.path.exists(part1_path) or os.path.exists(part2_path):
        return Error()

    with open(template_path) as f:
        template_src = f.read()
        rendered_template = template_src.format(day=day)

    with open(part1_path, "w") as f:
        f.write(rendered_template)

    shutil.copy(part1_path, part2_path)

    return None


def new_day(day: int, year: int) -> None:
    if isinstance(generate_part(TEMPLATE_PATH, day), Error):
        msg = f"The template for day {day} already exists!"
        print(colored(msg, "light_red"))
        return

    download_input(year, day)


def submit(year: int, day: int, answer: Any, part2: bool) -> None:
    response: httpx.Response = httpx.post(
        f"https://adventofcode.com/{year}/day/{day}/answer",
        headers=get_headers(),
        data={
            "level": 2 if part2 else 1,
            "answer": answer,
        },
    )
    response.raise_for_status()

    raw = response.content.decode()

    # TODO: Code this in a way that does not default to Right Answer by default
    print(
        colored("Wrong answer!", "red")
        if "That's not the right answer." in raw
        else (
            colored("Answer cooldown", "yellow")
            if "You gave an answer too recently;" in raw
            else colored("Right answer!", "green")
        )
    )


def main(argv: Sequence[str] | None = None) -> int:
    today = datetime.now()

    parser = argparse.ArgumentParser()
    subparser = parser.add_subparsers(
        title="command",
        dest="command",
        required=True,
    )

    new_day_parser = subparser.add_parser("new")
    new_day_parser.add_argument(
        "--day",
        type=int,
        default=today.day,
    )
    new_day_parser.add_argument(
        "--year",
        type=int,
        default=today.year,
    )

    submit_parser = subparser.add_parser("submit")
    submit_parser.add_argument("answer")
    submit_parser.add_argument(
        "--day",
        type=int,
        default=today.day,
    )
    submit_parser.add_argument(
        "--year",
        type=int,
        default=today.year,
    )
    submit_parser.add_argument(
        "--part2",
        action=argparse.BooleanOptionalAction,
        default=False,
    )

    args = parser.parse_args(argv)

    if args.command == "new":
        new_day(args.day, args.year)
        return 0

    if args.command == "submit":
        submit(
            args.year,
            args.day,
            args.answer,
            args.part2,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
