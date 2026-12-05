import re
from functools import cache

InputType = list[tuple[str, tuple[int, ...]]]


def read_input(inp: str) -> InputType:
    inputs: InputType = []
    for line in inp.splitlines():
        condition, springs = line.strip().split()
        inputs.append((condition, tuple(int(spring) for spring in springs.split(","))))

    return inputs


def validate(condition: str, springs: tuple[int, ...]) -> bool:
    gen_springs = [len(s) for s in condition.split(".") if len(s) > 0]
    return gen_springs == list(springs)


@cache
def count_combinations(condition: str, springs: tuple[int, ...]) -> int:
    if "?" not in condition:
        return int(validate(condition, springs))
    elif len(springs) == 0:
        return int("#" not in condition)

    condition = re.sub(r"^\.+", "", condition, count=1)

    q_remaining = len(re.findall(r"\?", condition))
    hash_remaining = sum(springs) - len(re.findall(r"#", condition))

    if hash_remaining == q_remaining:
        condition = condition.replace("?", "#")
        return int(validate(condition, springs))

    count = 0
    condition_dot = condition.replace("?", ".", 1).split(".")
    if len(condition_dot[0]) == springs[0]:
        count += count_combinations(".".join(condition_dot[1:]), springs[1:])
    elif len(condition_dot[0]) == 0:
        count += count_combinations(condition[1:], springs)

    count += count_combinations(condition.replace("?", "#", 1), springs)

    return count


@cache
def find(key: tuple[str, tuple[int, ...]]):
    """Solution posted by X_Elf in python discord server"""
    match key:
        case "", springs:
            return not springs
        case condition, ():
            return "#" not in condition
        case condition, springs:
            if condition[0] == "#":
                s1 = 0
            else:
                s1 = find((condition[1:], springs))

            if "." not in condition[: springs[0]] and condition[springs[0]] != "#":
                s2 = find((condition[springs[0] + 1 :], springs[1:]))
            else:
                s2 = 0

            return s1 + s2


def part1(inp: str):
    count = 0

    for condition, springs in read_input(inp):
        count += count_combinations(condition, springs)

    return count


def part2(inp: str):
    count = 0

    for condition_, springs_ in read_input(inp):
        condition = ""
        springs: tuple[int, ...] = ()
        for _ in range(5):
            condition += condition_ + "?"
            springs = (*springs, *springs_)
        condition = f".{condition[:-1]}."
        count += find((condition, springs))

    return count
