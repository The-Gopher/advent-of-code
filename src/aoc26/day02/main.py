from pathlib import Path
from typing import Tuple
from itertools import repeat

INPUT_FILE = Path(__file__).parent / "input"
# INPUT_FILE = Path(__file__).parent / "example"


MAP = "roygbv"


class Map:
    def __init__(self, value):
        self._value = value

    def find(self, value, start) -> int:
        idx = start % len(self._value)
        for i, val_c in enumerate(self._value[idx:]):
            if val_c == value:
                return start + i
        for i, val_c in enumerate(self._value[:idx]):
            if val_c == value:
                return start + i + (len(self._value) - idx)
        return 0


def parse_input(input_file: Path) -> Tuple[str, ...]:
    return tuple(input_file.read_text().split("\n"))


PROGRAMS = parse_input(INPUT_FILE)


def run_program(map: Map, program: str) -> int:
    idx = 0
    for waypoint in program:
        idx = map.find(waypoint, idx + 1)
    return idx


def step1():
    m = Map(MAP)
    for program in PROGRAMS:
        program, expected = program.split(" ", 2)
        print(expected, run_program(m, program))


def reprogram(program: str) -> str:
    return "".join(
        sorted(program, key=lambda x: 10 if x == "r" else MAP.find(x), reverse=True)
    )


def step2():
    print(reprogram("vrvbvg"))
    m = Map(MAP)
    print(run_program(m, "rvvvbg"))
    print(run_program(m, "vvvbgr"))

    print(55, run_program(m, reprogram("groovyyoyo")))
    print(103, run_program(m, reprogram("roygbvroygbvroygbv")))

    print(run_program(m, reprogram(INPUT_FILE.read_text().strip())))


if __name__ == "__main__":
    step1()
    step2()
