from aoc import example_path, input_path
from collections import Counter

WAYPOINTS = "roygbv"

def best_next(current_idx, potential_next_idx):
    correction = potential_next_idx - current_idx
    if correction > 0:
        return correction
    elif correction == 0:
        return len(WAYPOINTS)
    else:
        # Add correction to subtract it
        return len(WAYPOINTS) + correction

def part1(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    instructions = lines[0]
    current_in_waypoint = 0
    total_distance = 0
    for i in instructions:
        distance = WAYPOINTS.index(i)
        total_distance += best_next(current_in_waypoint, distance)
        current_in_waypoint = distance

    return total_distance


def part2(file: str):
    with open(file, encoding="utf-8") as f:
        lines = f.read().splitlines()

    counts = Counter(lines[0])
    current_key = 'r'
    # The first distance has no transition; they all count max (r => r)
    # Later distances will always have a bit less on the first, the rest max (r => y)
    starting_distance = len(WAYPOINTS) * counts.pop(current_key)
    total_distance = starting_distance

    while counts:
        current_idx = WAYPOINTS.index(current_key)
        best_distance, best_key = max((best_next(current_idx, WAYPOINTS.index(k)), k) for k, _ in counts.items())
        total_distance += best_distance
        total_distance += len(WAYPOINTS) * (counts.pop(best_key) - 1)

        current_key = best_key

    return total_distance


if __name__ == "__main__":
    print(part1(example_path()))
    print(part1(input_path()))

    print(part2(example_path()))
    print(part2(input_path()))
