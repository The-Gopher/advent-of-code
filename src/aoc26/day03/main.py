from pathlib import Path
import numpy as np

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


def step2():
    pass


if __name__ == "__main__":
    step1()
    step2()
