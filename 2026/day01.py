from aoc import example_path, input_path
from collections import Counter
from math import prod


def ordered_array(lines: list[str]):
    return [x for x, _ in Counter(map(int, lines)).most_common()]


def part1(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    return prod(ordered_array(lines)[:3])


def part2(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()
    
    return prod(ordered_array(lines)[-3:])


if __name__ == "__main__":
    print(part1(example_path()))
    print(part1(input_path()))

    print(part2(example_path()))
    print(part2(input_path()))
