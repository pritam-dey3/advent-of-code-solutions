from __future__ import annotations

import itertools

from grids import Cell, Grid


class Ground(Cell):
    def __init__(self, loc: complex, direction) -> None:
        super().__init__(loc)
        self.direction = direction

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Ground):
            raise TypeError(f"Cannot compare Ground with {type(other)}")

        if self.loc.imag != other.loc.imag:
            return self.loc.imag < other.loc.imag
        else:
            return self.loc.real < other.loc.real


InputType = list[str]


def read_input(inp: str) -> InputType:
    lines = inp.splitlines(keepends=True)
    return lines


def load_grounds(lines: list[str]) -> Grid[Ground]:
    grid = Grid({}, [])
    loc = 0 + 0j
    for line in lines:
        # ic(line, line.strip().split())
        direction_, n, _ = line.strip().split()
        match direction_:
            case "R":
                direction = 1
            case "L":
                direction = -1
            case "U":
                direction = -1j
            case "D":
                direction = 1j
            case _:
                raise ValueError("Invalid direction")
        loc += int(n) * direction
        grid.add(Ground(loc, int(n) * direction))
    return grid


def get_interior_pts(grounds: Grid[Ground]) -> float:
    n_boundary_pts = sum(abs(g.direction) - 1 for g in grounds.dict.values()) + len(
        grounds.dict
    )

    coordinates: list[tuple[float, float]] = []
    start_loc, start_ground = next(iter(grounds.dict.items()))
    current_loc, current_ground = start_loc, start_ground

    while True:
        coordinates.append((current_loc.real, current_loc.imag))
        current_ground = current_ground.go(-current_ground.direction)
        current_loc = current_ground.loc
        if current_loc == start_loc:
            break

    coordinates = coordinates + coordinates[0:1]
    area = 0.5 * abs(
        sum(
            x0 * y1 - x1 * y0
            for ((x0, y0), (x1, y1)) in itertools.pairwise(coordinates)
        )
    )

    n_interior_pts = int(area - n_boundary_pts / 2 + 1)
    return n_interior_pts + n_boundary_pts


def part1(inp: str):
    inp = read_input(inp)
    grounds = load_grounds(inp)

    res = get_interior_pts(grounds)
    # res += sum(abs(g.direction) - 1 for g in grounds.dict.values()) + 2
    return res


def load_grounds_2(lines: list[str]) -> Grid[Ground]:
    grid = Grid({}, [])
    loc = 0 + 0j

    for line in lines:
        direction_, n, color = line.strip().split()
        direction_ = color[-2]
        n = int(color[2:-2], 16)

        match direction_:
            case "0":
                direction = 1
            case "2":
                direction = -1
            case "3":
                direction = -1j
            case "1":
                direction = 1j
            case _:
                raise ValueError("Invalid direction")
        loc += n * direction
        grid.add(Ground(loc, n * direction))

    return grid


def part2(inp: str):
    inp = read_input(inp)
    grounds = load_grounds_2(inp)

    res = get_interior_pts(grounds)
    return res
