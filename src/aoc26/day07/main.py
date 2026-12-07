from pathlib import Path
from dataclasses import dataclass
import re

INPUT_FILE = Path(__file__).parent / "input"
# INPUT_FILE = Path(__file__).parent / "example"


@dataclass
class Absolute:
    x: int
    y: int

    def from_points(self, points: dict[str, Absolute]) -> None | Absolute:
        return self


ABSOLUTE_REGEX = re.compile(r"^(?P<ref>[A-Z]+) is at (?P<dx>[0-9]+),(?P<dy>[0-9]+)$")


@dataclass
class Relative:
    dx: int
    dy: int

    ref: str

    def from_points(self, points: dict[str, Absolute]) -> None | Absolute:
        ref_point = points.get(self.ref)
        if ref_point is None:
            return None
        return Absolute(ref_point.x + self.dx, ref_point.y + self.dy)


RELATIVE_REGEX = re.compile(
    r"^(?P<ref>[A-Z]+) is (?P<dx>[0-9+-]+),(?P<dy>[0-9+-]+) from (?P<tref>[A-Z]+)$"
)


@dataclass
class Middle:
    ref1: str
    ref2: str

    def from_points(self, points: dict[str, Absolute]) -> None | Absolute:
        ref_point1 = points.get(self.ref1)
        ref_point2 = points.get(self.ref2)
        if ref_point1 is None or ref_point2 is None:
            return None

        return Absolute(
            (ref_point1.x + ref_point2.x) // 2, (ref_point1.y + ref_point2.y) // 2
        )


MIDDLE_REGEX = re.compile(
    r"^(?P<ref>[A-Z]+) is between (?P<ref1>[A-Z]+) (?P<ref2>[A-Z]+)$"
)


def parse_input(input_file: Path) -> dict[str, Absolute | Relative | Middle]:
    def processes(line: str) -> tuple[str, Absolute | Relative | Middle]:
        if "is at" in line:
            ref, coords = line.split(" is at ", 2)
            x, y = coords.split(",")
            return ref, Absolute(int(x), int(y))
        elif "is between" in line:
            ref, refs = line.split(" is between ")
            ref1, ref2 = refs.split(" and ")
            return ref, Middle(ref1, ref2)
        else:
            match = RELATIVE_REGEX.match(line)
            if match is None:
                raise ValueError()
            groups = match.groupdict()
            return groups["ref"], Relative(
                int(groups["dx"]), int(groups["dy"]), groups["tref"]
            )

    return dict(processes(line) for line in input_file.read_text().splitlines())


INPUT = parse_input(INPUT_FILE)


def step1():
    ref_map: dict[str, Absolute] = {}

    while len(ref_map) < len(INPUT):
        unplaced_start = len(INPUT) - len(ref_map)
        for ref, point in INPUT.items():
            if ref in ref_map:
                continue

            absolute_point = point.from_points(ref_map)
            if absolute_point is not None:
                ref_map[ref] = absolute_point

        unplaced_end = len(INPUT) - len(ref_map)
        if unplaced_start == unplaced_end:
            break

    print(f"{ref_map["SHOVEL"].x},{ref_map['SHOVEL'].y}")


def step2():
    pass


if __name__ == "__main__":
    step1()
    step2()
