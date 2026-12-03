import itertools
from functools import cache

InputType = list[tuple[str, ...]]


def read_input(inp: str) -> list[InputType]:
    patterns: list[InputType] = []

    line_groups: list[list[str]] = []

    lines = inp.splitlines(keepends=True)

    curr_group: list[str] = []
    for line in lines:
        if len(line.strip()) == 0:
            line_groups.append(curr_group)
            curr_group = []
        else:
            curr_group.append(line.strip())
    line_groups.append(curr_group)

    for group in line_groups:
        tmp = []
        for group_line in group:
            tmp.append(tuple(group_line))
        patterns.append(tmp)

    return patterns


@cache
def row_id(row: tuple[str, ...]) -> int:
    return hash(row)


def find_reflection_point_in_rows(pattern: InputType) -> int | None:
    rows = [row_id(row) for row in pattern]

    potential_reflection_points = set()
    for i, (r1, r2) in enumerate(itertools.pairwise(rows)):
        if r1 == r2:
            potential_reflection_points.add(i + 1)

    for refl in potential_reflection_points:
        if all(r1 == r2 for r1, r2 in zip(rows[refl:], rows[refl - 1 :: -1])):
            return refl
    return None


def part1(inp: str):
    inp = read_input(inp)
    rows = 0
    cols = 0
    for pattern in inp:
        refl = find_reflection_point_in_rows(pattern)
        if refl is not None:
            rows += refl
            continue

        refl = find_reflection_point_in_rows(list(map(tuple, zip(*pattern))))
        if refl is not None:
            cols += refl
            continue

        raise ValueError("No reflection point found")
    return 100 * rows + cols


def find_new_reflection_points_in_rows(pattern: InputType) -> int | None:
    prev_refl = find_reflection_point_in_rows(pattern)

    for new_refl in range(1, len(pattern)):
        if new_refl == prev_refl:
            continue

        if (
            max(
                difference(r1, r2)
                for r1, r2 in zip(pattern[new_refl:], pattern[new_refl - 1 :: -1])
            )
            == 1
        ):
            return new_refl

    return None


def difference(a: tuple[str, ...], b: tuple[str, ...]) -> int:
    return sum(1 for x, y in zip(a, b) if x != y)


def part2(inp: str):
    inp = read_input(inp)
    rows = 0
    cols = 0
    for pattern in inp:
        refl = find_new_reflection_points_in_rows(pattern)
        if refl is not None:
            rows += refl
            continue

        refl = find_new_reflection_points_in_rows(list(map(tuple, zip(*pattern))))
        if refl is not None:
            cols += refl
            continue

        raise ValueError("No reflection point found")
    return 100 * rows + cols
