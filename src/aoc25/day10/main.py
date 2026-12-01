from collections import Counter
from math import prod
from pathlib import Path
from itertools import combinations, product
import re
import dataclasses


INPUT = Path(__file__).parent / "input"
INPUT = Path(__file__).parent / "example"

# [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
regex = re.compile(r"^\[([\.#]+)\] ([\(\) 0-9,]+) \{([0-9,]+)\}$")


@dataclasses.dataclass
class Line:
    light_pattern: str
    buttons: list[set[int]]
    power: list[int]


def count_required_buttons(line: Line) -> int:
    required_pattern = {i for i, c in enumerate(line.light_pattern) if c == "#"}
    for button_count in range(1, len(line.buttons) + 1):
        for button_combination in combinations(range(len(line.buttons)), button_count):
            toggled = Counter(
                [
                    i
                    for button_index in button_combination
                    for i in line.buttons[button_index]
                ]
            )

            on_lights = {a for a, b in toggled.items() if b % 2 == 1}
            if on_lights == required_pattern:
                return button_count

    raise ValueError("No combination found")


def step1():
    lines = [
        Line(
            light_pattern=match.group(1),
            buttons=[
                (
                    set(int(x) for x in group.strip().split(","))
                    if group.strip()
                    else set()
                )
                for group in match.group(2).strip(" ()").replace(" ", "").split(")(")
            ],
            power=[int(x) for x in match.group(3).strip().split(",")],
        )
        for match in [regex.match(line) for line in INPUT.read_text().splitlines()]
        if match
    ]
    result = 0
    for line in lines:
        result += count_required_buttons(line)

    print(result)


def step2():
    lines = [
        Line(
            light_pattern=match.group(1),
            buttons=[
                (
                    set(int(x) for x in group.strip().split(","))
                    if group.strip()
                    else set()
                )
                for group in match.group(2).strip(" ()").replace(" ", "").split(")(")
            ],
            power=[int(x) for x in match.group(3).strip().split(",")],
        )
        for match in [regex.match(line) for line in INPUT.read_text().splitlines()]
        if match
    ]
    total = 0
    for line in lines:
        line_val = solve_step2(line)
        print(f"Line value: {line_val}")
        total += line_val


def solve_step2(line: Line):
    presses = [0] * len(line.buttons)

    def iter_answers(line: Line):
        max_power = max(line.power)
        for presses in product(*(range(0, max_power + 1) for _ in line.buttons)):
            jotage = [
                sum(
                    presses[button_idx] if light_idx in button else 0
                    for button_idx, button in enumerate(line.buttons)
                )
                for light_idx in range(len(line.power))
            ]
            if any(jotage[idx] != line.power[idx] for idx in range(len(line.power))):
                continue
            yield presses

    return sorted(sum(presses) for presses in iter_answers(line))[0]


if __name__ == "__main__":
    step1()
    step2()
