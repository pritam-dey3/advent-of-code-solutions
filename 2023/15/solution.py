from collections import defaultdict
from collections.abc import Generator
from typing import Any

from icecream import ic  # type: ignore

InputType = list[str]


def read_input(inp: str) -> InputType:
    return inp.replace("\r", "").split(",")


def hash_algo(step: str) -> int:
    current_value = 0
    for char in step:
        current_value += ord(char)
        current_value *= 17
        current_value %= 256

    return current_value


def part1(inp: str):
    inp = read_input(inp)
    res = 0
    for step in inp:
        res += hash_algo(step)
        # ic(step, res)

    return res


class Lens:
    def __init__(self, label: str, focal_length: int | None = None) -> None:
        self.label = label
        self.focal_length = focal_length

    def __eq__(self, other: object) -> bool:
        if isinstance(other, str):
            return self.label == other
        elif not isinstance(other, Lens):
            raise TypeError("Can only compare Lens to Lens")
        return self.label == other.label

    def __str__(self) -> str:
        return f"[{self.label} {self.focal_length}]"

    def __hash__(self) -> int:
        return hash_algo(self.label)


def iter_steps(inp: InputType) -> Generator[Lens, Any]:
    for step in inp:
        if "=" in step:
            label, focal_length_ = step.split("=")
            focal_length = int(focal_length_)
            yield Lens(label, focal_length)
        else:
            label = step[:-1]
            focal_length = None
            yield Lens(label)


def calculate_fousing_power(boxes: dict[int, list[Lens]]) -> int:
    res = 0
    for idx, box in boxes.items():
        for slot, lens in enumerate(box):
            assert lens.focal_length is not None, f"lens {lens} has no focal length"
            res += (idx + 1) * (slot + 1) * lens.focal_length
    return res


def part2(inp: str):
    inp = read_input(inp)
    boxes: dict[int, list[Lens]] = defaultdict(list)
    for lens in iter_steps(inp):
        target_box = boxes[hash_algo(lens.label)]
        if lens.focal_length is not None:
            if lens in target_box:
                target_box[target_box.index(lens)].focal_length = lens.focal_length
            else:
                target_box.append(lens)
        else:
            try:
                target_box.remove(lens)
            except ValueError:
                pass
        ic(lens)
        ic(boxes)

    res = calculate_fousing_power(boxes)
    return res
