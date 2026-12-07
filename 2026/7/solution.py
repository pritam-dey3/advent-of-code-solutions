import re

import numpy as np


def get_instructions(inp: str):
    instructions: dict[str, str] = {}
    for line in inp.splitlines():
        k, v = line.split(" is ")
        instructions[k] = v
    return instructions


def find_location(name: str, instructions: dict[str, str]) -> np.ndarray:
    instr = instructions[name]
    if m := re.match(r"at (\d+,\d+)", instr):
        return np.array([int(v) for v in m.group(1).split(",")])
    elif m := re.match(r"([+-]\d+,[+-]\d+) from (\w+)", instr):
        # print(m.groups())
        return np.array([int(v) for v in m.group(1).split(",")]) + find_location(
            m.group(2), instructions
        )
    elif m := re.match(r"between (\w+) and (\w+)", instr):
        return (
            find_location(m.group(1), instructions)
            + find_location(m.group(2), instructions)
        ) * 0.5
    else:
        raise ValueError(f"Unparsable instruction: {instr}")


def part1(inp: str):
    instructions = get_instructions(inp)

    return ",".join(str(int(v)) for v in find_location("SHOVEL", instructions))


def advanced_find_location(name: str, instructions: dict[str, str]):
    if name in instructions:
        return find_location(name, instructions)


def part2(inp: str):
    loc_names = re.findall(r"\b[A-Z]+\b", inp, re.MULTILINE)
    instructions = get_instructions(inp)
    for name in set(loc_names):
        if name in instructions:
            continue
        print(f"{name} => {len(re.findall(rf'\b{name}\b', inp, re.MULTILINE))}")
