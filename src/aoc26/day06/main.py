from pathlib import Path
from collections import Counter, defaultdict
import re
import numpy as np

INPUT_FILE = Path(__file__).parent / "input"
# INPUT_FILE = Path(__file__).parent / "example"

LINE_REGEX = re.compile(r"^(\d+)-([\d,]+)$")


def parse_input(input_file: Path) -> dict[int, list[int]]:
    ret = defaultdict(list)
    for line in input_file.read_text().splitlines():
        line_match = LINE_REGEX.match(line)
        if not line_match:
            raise ValueError(f"Invalid line: {line}")
        a, rest = line_match.groups()
        rest = rest.split(",")

        for other in rest:

            ret[int(a)].append(int(other))
            ret[int(other)].append(int(a))

    return ret


INPUT = parse_input(INPUT_FILE)


def get_map(INPUT: dict[int, list[int]]) -> np.ndarray:
    point_count = len(INPUT.keys())
    map_size = 3 if point_count == 9 else 41
    map_array = np.empty((map_size, map_size), dtype=np.int64)

    corners = [key for key, value in INPUT.items() if len(value) == 2]
    edges = {key for key, value in INPUT.items() if len(value) <= 3}

    placed = set()

    top_left = min(corners)
    map_array[(0, 0)] = top_left
    placed.add(top_left)

    # Map top row
    for col_idx in range(1, map_size):
        left_val = map_array[0, col_idx - 1]
        left_val_neighbors = set(INPUT[left_val])

        left_val_neighbor_edges = (set(INPUT[left_val]) & edges) - placed

        next_value = min(left_val_neighbor_edges)
        map_array[(0, col_idx)] = next_value
        placed.add(next_value)

    # Map subsiquent rows
    for row_idx in range(1, map_size):
        for col_idx in range(map_size):
            neighbor_up = map_array[row_idx - 1, col_idx]
            neighbor_up_neighbors = set(INPUT[neighbor_up]) - placed

            map_array[row_idx, col_idx] = min(neighbor_up_neighbors)
            placed.add(min(neighbor_up_neighbors))

    return map_array


def step1():
    map_array = get_map(INPUT)
    map_size = map_array.shape[0]
    print(map_array[map_size // 2, map_size // 2])


def reorder(map_size: int, cordinate: tuple[int, int]) -> list[tuple[int, int]]:
    a, b = cordinate
    return [(a, b), (map_size - a, b), (a, map_size - b), (map_size - b, map_size - a)]


def find_index(asdfasf: np.ndarray, value: int) -> tuple[int, int]:
    for i in range(asdfasf.shape[0]):
        for j in range(asdfasf.shape[1]):
            if asdfasf[i, j] == value:
                return (i, j)

    raise ValueError("asdaf")


def step2():
    x = get_map(INPUT)
    map_size = x.shape[0]

    one_src = find_index(x, 1)
    one_dst = (47, 30)
    two_src = find_index(x, 2)
    two_dst = (29, 59)
    three_src = find_index(x, 3)
    three_dst = (56, 35)

    src_pts = np.array([one_src, two_src, three_src], dtype=float)
    dst_pts = np.array([one_dst, two_dst, three_dst], dtype=float)

    # Append 1s for homogeneous coordinates -> shape (3, 3)
    src_h = np.hstack([src_pts, np.ones((3, 1))])
    dst_h = np.hstack([dst_pts, np.ones((3, 1))])

    # Solve src_h @ M.T = dst_h and transpose to get the 3x3 matrix M
    M = np.linalg.solve(src_h, dst_h).T

    target_src = find_index(x, 2026)
    target_dst = (M @ np.append(target_src, 1))[:2]
    print(target_dst)


if __name__ == "__main__":
    step1()
    step2()
