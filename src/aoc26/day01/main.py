from pathlib import Path
from collections import Counter
from math import prod

INPUT_FILE = Path(__file__).parent / "input"
# INPUT_FILE = Path(__file__).parent / "example"


def parse_input(input_file: Path):
    return input_file.read_text().splitlines()


INPUT = parse_input(INPUT_FILE)


def step1():
    count_value = sorted([(count, value) for value, count in Counter(INPUT).items()])
    top_3 = [int(value) for _, value in count_value[-3:]]
    print(prod(top_3))


def step2():
    count_value = sorted([(count, value) for value, count in Counter(INPUT).items()])
    top_3 = [int(value) for _, value in count_value[:3]]
    print(prod(top_3))


if __name__ == "__main__":
    step1()
    step2()
