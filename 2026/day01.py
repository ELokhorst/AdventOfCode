from aoc import example_path, input_path
from collections import Counter
import math


def part1(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    most_common = [int(x) for x, _ in Counter(lines).most_common(3)]

    return math.prod(most_common)


def part2(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    counter = Counter(lines)
    # Not the cleanest, but easily does the job :)
    last_three = [x for x, _ in counter.most_common(len(counter))][-3:]
    
    return math.prod([int(x) for x in last_three])


if __name__ == "__main__":
    print(part1(example_path()))
    print(part1(input_path()))

    print(part2(example_path()))
    print(part2(input_path()))
