from pathlib import Path
import numpy as np
from itertools import combinations
from typing import List

INPUT_FILE = Path(__file__).parent / "input"
# INPUT_FILE = Path(__file__).parent / "example"


def parse_input(input_file: Path):
    x = [
        [1 if c == "#" else 0 for c in line]
        for line in input_file.read_text().splitlines()
    ]
    return np.array(x, dtype=bool)


INPUT = parse_input(INPUT_FILE)


def step1():
    cnt = 0
    rows, columns = INPUT.shape
    for top_row_idx in range(rows):
        for left_idx in range(columns):
            if not INPUT[top_row_idx][left_idx]:
                continue

            for right_idx in range(left_idx + 1, columns):
                if not INPUT[top_row_idx][right_idx]:
                    continue

                side_length = right_idx - left_idx
                bottom_row_idx = top_row_idx + side_length
                if bottom_row_idx >= rows:
                    continue

                if not (
                    INPUT[bottom_row_idx][left_idx] and INPUT[bottom_row_idx][right_idx]
                ):
                    continue
                cnt += 1
    print(cnt)


def check_for_square(point_a: List[int], point_b: List[int]):
    rows, columns = INPUT.shape

    (row_a, col_a), (row_b, col_b) = sorted([point_a, point_b])

    d_row = row_b - row_a
    d_col = col_b - col_a

    row_c = row_b + d_col
    col_c = col_b - d_row

    row_d = row_a + d_col
    col_d = col_a - d_row

    if (
        row_c < 0
        or row_c >= rows
        or col_c < 0
        or col_c >= columns
        or not INPUT[row_c][col_c]
    ):
        return False

    if (
        row_d < 0
        or row_d >= rows
        or col_d < 0
        or col_d >= columns
        or not INPUT[row_d][col_d]
    ):
        return

    return True


def step2():
    cnt = 0
    tree_locations = np.argwhere(INPUT).tolist()

    for point_a, point_b in combinations(tree_locations, 2):
        if check_for_square(point_a, point_b):
            cnt += 1

    # This /should/ be cnt // 4 but I'm having issues getting the rotation correct
    print(cnt // 2)


if __name__ == "__main__":
    step1()
    step2()
