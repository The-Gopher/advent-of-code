from os import access
from pathlib import Path
from collections import Counter
from typing import Dict, Callable, List

INPUT_FILE = Path(__file__).parent / "input"
INPUT_FILE = Path(__file__).parent / "example"


def add_n(character: str):
    return lambda x: str(int(x + character))


def times_n(character: str):
    return lambda x: str(int(x) * int(character))


def divide_n(character: str):
    return lambda x: str(int(x) // int(character))


def replace_ab(a: str, b: str):
    return lambda x: x.replace(a, b)


def octal():
    return lambda x: oct(int(x))[2:]


def bksp():
    return lambda x: x[:-1] if len(x) > 1 else "0"


def nop():
    return lambda x: x


EXAMPLE_INPUT: Dict[str, Callable[[str], str]] = {
    "[9]": add_n("9"),
    "[*9]": times_n("9"),
    "[/2]": divide_n("2"),
    "[1->9]": replace_ab("1", "9"),
    "[oct]": octal(),
    "[bksp]": bksp(),
    "[nop]": nop(),
}

MY_INPUT: Dict[str, Callable[[str], str]] = {
    "[1->9]": replace_ab("1", "9"),
    "[5]": add_n("5"),
    "[/3]": divide_n("3"),
    "[0->1]": replace_ab("0", "1"),  # TODO - Make sure "" -> "1"
    "[oct]": octal(),
    "[9]": add_n("9"),
    "[*7]": times_n("7"),
    "[bksp]": bksp(),
    "[*9]": times_n("9"),
    "[nop]": nop(),
}

INPUT = MY_INPUT


def eval_functions(start_val: str, keys: List[str]):
    if not keys:
        return start_val
    return eval_functions(INPUT[keys[0]](start_val), keys[1:])


def step1():
    keys = list(INPUT.keys())
    out = {}
    for key1 in keys:
        for key2 in keys:
            for key3 in keys:
                key_list = [key1, key2, key3]
                value = eval_functions("0", key_list)
                out[value] = key_list
    print(out)
    print(sum(set(int(x) for x in out.keys())))


def step2():
    to_explore = ["0"]
    accessable = set()

    while to_explore:
        value = to_explore.pop()
        accessable.add(value)

        for fn in INPUT.values():
            value2 = fn(value)
            if value == value2:
                pass
            elif len(value2) >= 4:
                pass
            elif value2 in accessable:
                pass
            elif value2 in to_explore:
                pass
            else:
                to_explore.append(value2)
    print(sum(int(x) for x in accessable))


if __name__ == "__main__":
    step1()
    step2()
