"""Command line: ``aoc new`` / ``aoc fetch`` (or ``python -m aoc ...``)."""

import argparse
import sys
from datetime import datetime

from .core import EST, ROOT, YearDay, example_path, input_path

TEMPLATE = '''\
from aoc import example_path, input_path


def part1(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    return 0


def part2(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    return 0


if __name__ == "__main__":
    print(part1(example_path()))
    print(part1(input_path()))

    print(part2(example_path()))
    print(part2(input_path()))
'''


def _default_day(year: int | None, day: int | None) -> YearDay:
    match year, day:
        case int(), int():
            return year, day
        case int(), None:
            sys.exit("Give both year and day, e.g. `aoc new 2025 3`.")
    now = datetime.now(EST)
    if now.month != 12:
        sys.exit("It is not December (US Eastern time); give year and day explicitly.")
    return now.year, now.day


def _fetch(year: int, day: int) -> None:
    for what, fetch in (("input", input_path), ("example", example_path)):
        try:
            fetch(year, day)
        except Exception as err:  # noqa: BLE001 - show a friendly message
            print(f"[aoc] could not fetch {what}: {err}")


def cmd_new(args: argparse.Namespace) -> None:
    year, day = _default_day(args.year, args.day)
    script = ROOT / str(year) / f"day{day:02d}.py"
    script.parent.mkdir(parents=True, exist_ok=True)
    if script.exists():
        print(f"[aoc] {script.relative_to(ROOT)} already exists, leaving it alone")
    else:
        script.write_text(TEMPLATE, encoding="utf-8")
        print(f"[aoc] created {script.relative_to(ROOT)}")
    _fetch(year, day)
    print(f"[aoc] puzzle: https://adventofcode.com/{year}/day/{day}")


def cmd_fetch(args: argparse.Namespace) -> None:
    _fetch(*_default_day(args.year, args.day))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code helpers")
    sub = parser.add_subparsers(dest="command", required=True)

    for name, func, help_text in (
        ("new", cmd_new, "create YYYY/dayNN.py from a template and fetch input + example"),
        ("fetch", cmd_fetch, "only fetch input + example"),
    ):
        p = sub.add_parser(name, help=help_text)
        p.add_argument("year", nargs="?", type=int, help="default: today's puzzle")
        p.add_argument("day", nargs="?", type=int, help="default: today's puzzle")
        p.set_defaults(func=func)

    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
