from pathlib import Path
from collections import Counter
from itertools import repeat

INPUT_FILE = Path(__file__).parent / "input"
# INPUT_FILE = Path(__file__).parent / "example"


def parse_input(input_file: Path) -> list[str]:
    return input_file.read_text().split("\n")


INPUT = parse_input(INPUT_FILE)


def list_repeat(value: list, max: int | None = None):
    cnt = 0
    while max is None or cnt < max:
        yield from value
        cnt += 1


def eval_program(i: int, line: str) -> str | None:
    program: list[str | list[str]] = [x if x != "?" else list() for x in line[:i]]

    for program_instruction, barcode_character in zip(list_repeat(program), line):
        if barcode_character == "?":
            # ? Matches everything
            pass
        elif isinstance(program_instruction, list):
            program_instruction.append(barcode_character)
        elif program_instruction != barcode_character:
            return None

    if all(len(x) <= 1 if isinstance(x, list) else True for x in program):
        converted = []
        for i in program:
            if isinstance(i, str):
                converted.append(i)
            elif isinstance(i, list) and len(i) == 1:
                converted.append(i[0])
            elif isinstance(i, list):
                converted.append("?")
            else:
                raise ValueError(i)
        return "".join(converted)
    return None


def find_program(line: str) -> str:
    for i in range(1, len(line)):
        if program := eval_program(i, line):
            return program
    return ""


def step1():
    cnt = 0
    for x in INPUT:
        cnt += len(find_program(x))
    print("Step 1:", cnt)

def step2():
    pass


if __name__ == "__main__":
    step1()
    step2()
