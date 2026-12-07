from aoc import example_path, input_path


def part1(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    total_x = len(lines[0])
    total_y = len(lines)
    grid = {(x, y): ch for y, line in enumerate(lines) for x, ch in enumerate(line) if ch == '#'}
    total_squares = 0

    for x, y in grid.keys():
        # Grab the lowest remainder as we need to find a square
        rest = min(total_x - x, total_y - y)
        # For each number in rest, see if there is a #
        for i in range(1, rest):
            if not grid.get((x + i, y + i)): continue
            if not grid.get((x + i, y)): continue
            if not grid.get((x, y + i)): continue
            total_squares += 1

    return total_squares


def part2(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    return 0


if __name__ == "__main__":
    print(part1(example_path()))
    print(part1(input_path()))

    # print(part2(example_path()))
    # print(part2(input_path()))
