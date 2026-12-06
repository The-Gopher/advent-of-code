from pathlib import Path
from collections import Counter, defaultdict
import re
import numpy as np

INPUT_FILE = Path(__file__).parent / "input"
# INPUT_FILE = Path(__file__).parent / "example"

# 3, 41

LINE_REGEX = re.compile(r"^(\d+)-([\d,]+)$")


def parse_input(input_file: Path) -> dict[str, list[str]]:
    ret = defaultdict(list)
    for line in input_file.read_text().splitlines():
        line_match = LINE_REGEX.match(line)
        if not line_match:
            raise ValueError(f"Invalid line: {line}")
        a, rest = line_match.groups()
        rest = rest.split(",")

        for other in rest:

            ret[a].append(other)
            ret[other].append(a)

    return ret


INPUT = parse_input(INPUT_FILE)


def step1():
    point_count = len(INPUT.keys())
    map_size = 3 if point_count == 9 else 41
    map_array: dict[tuple[int, int], str] = {}

    corners = [key for key, value in INPUT.items() if len(value) == 2]
    edges = {key for key, value in INPUT.items() if len(value) <= 3}

    placed = set()

    top_left = min(corners)
    print("top_left", top_left)
    map_array[(0, 0)] = top_left
    placed.add(top_left)

    print(map_array)

    # Map top row
    for col_idx in range(1, map_size):
        left_val = str(map_array[(0, col_idx - 1)])
        left_val_neighbors = set(INPUT[left_val])

        left_val_neighbor_edges = (set(INPUT[left_val]) & edges) - placed

        print(left_val, left_val_neighbors, left_val_neighbor_edges)
        print(map_array)

        next_value = min(left_val_neighbor_edges)
        map_array[(0, col_idx)] = next_value
        placed.add(next_value)

    # Map subsiquent rows
    for row_idx in range(1, map_size):
        for col_idx in range(map_size):
            neighbor_up = str(map_array[(row_idx - 1, col_idx)])
            neighbor_up_neighbors = set(INPUT[neighbor_up]) - placed

            if len(neighbor_up_neighbors) == 0:
                print(neighbor_up, neighbor_up_neighbors)
            map_array[row_idx, col_idx] = min(neighbor_up_neighbors)
            placed.add(min(neighbor_up_neighbors))

    print(map_array[map_size // 2, map_size // 2])


def step2():
    pass


if __name__ == "__main__":
    step1()
    step2()
