import re
from collections.abc import Callable
from functools import partial
from itertools import product
from typing import Literal


def box_a(current_inp: int, value: str):
    return int(str(current_inp) + value)


def star_a(current_inp: int, value: str):
    return current_inp * int(value)


def div_a(current_inp: int, value: str):
    return current_inp // int(value)


def a_to_b(current_inp: int, value: str):
    old, new = value.split("->")
    return int(str(current_inp).replace(old, new))


def oct_repr(current_inp: int, value: Literal["oct"] = "oct"):
    return int(oct(current_inp)[2:])


def bksp(current_inp: int, value: Literal["bksp"] = "bksp"):
    return current_inp // 10


patterns = {
    "box_a": r"\[(\d)\]",
    "star_a": r"\[\*(\d)\]",
    "div_a": r"\[\/(\d)\]",
    "a_to_b": r"\[(\d->\d)\]",
    "oct_repr": r"\[(oct)\]",
    "bksp": r"\[(bksp)\]",
}


def get_buttons(inp: str):
    buttons = {}
    for key, pat in patterns.items():
        values = re.findall(pat, inp)
        for v in values:
            buttons[f"{key}-{v}"] = partial(globals()[key], value=v)
    return buttons


def part1(inp: str):
    buttons = get_buttons(inp)
    # print(globals()["box_a"](5, value="9"))
    # print(buttons["[*9]"](5))

    all_nums = set()
    for seq in product(buttons.keys(), repeat=3):
        num = 0
        # print(" ".join(seq), end="\t")
        for op in seq:
            num = buttons[op](num)
        # print(num)
        all_nums.add(num)
    return sum(all_nums)


class Num:
    def __init__(self, value: int):
        self.value = value

    def apply_op(self, op: Callable[[int], int]):
        return Num(op(self.value))

    def __eq__(self, other: object):
        if isinstance(other, Num):
            return self.value == other.value
        else:
            return False

    def __hash__(self):
        return self.value


def part2(inp: str):
    buttons = get_buttons(inp)

    unbranched = set()
    finished = set()
    total = 0
    unbranched.add(Num(0))

    while len(unbranched) != 0:
        num = unbranched.pop()
        for op in buttons.values():
            new_num = num.apply_op(op)
            if new_num == num:
                continue
            if new_num.value > 9999:
                continue
            if new_num not in unbranched and new_num not in finished:
                unbranched.add(new_num)
        finished.add(num)
        total += num.value
        # print(" ".join(str(num.value) for num in unbranched))
        # print(total)
        # print()

    return total