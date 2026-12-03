from __future__ import annotations

import sys
from copy import deepcopy

from grids import Cell, Grid


class Tile(Cell):
    def __init__(self, loc: complex, kind: str) -> None:
        super().__init__(loc)
        self.kind = kind
        self.energy_direction: complex | None = None

    def __repr__(self) -> str:
        return self.kind if not self.energy_direction else "#"


InputType = Grid[Tile]


def read_input(inp: str) -> InputType:
    lines = inp.splitlines(keepends=True)

    tiles = []
    for i, line in enumerate(lines):
        row = []
        for j, char in enumerate(line.strip()):
            loc = i + j * 1j
            row.append(Tile(loc, char))
        tiles.append(row)

    return Grid.from_2d_array(tiles)


class Beam:
    def __init__(self, grid: InputType, loc: complex, direction: complex) -> None:
        self.grid = grid
        self.loc = loc
        self.direction = direction

    def propagate(self) -> None:
        try:
            tile = self.grid[self.loc]
        except KeyError:
            return
        if tile.energy_direction == self.direction:
            return

        tile.energy_direction = self.direction

        match tile.kind:
            case "/":
                match self.direction:
                    case 1j | -1j:
                        self.direction *= 1j
                    case 1 | -1:
                        self.direction *= -1j
            case "\\":
                match self.direction:
                    case 1j | -1j:
                        self.direction *= -1j
                    case 1 | -1:
                        self.direction *= 1j
            case "-":
                match self.direction:
                    case 1 | -1:
                        new_beam = Beam(self.grid, self.loc, self.direction * -1j)
                        new_beam.propagate()
                        self.direction *= 1j
            case "|":
                match self.direction:
                    case 1j | -1j:
                        new_beam = Beam(self.grid, self.loc, self.direction * -1j)
                        new_beam.propagate()
                        self.direction *= 1j
        self.loc += self.direction
        self.propagate()


def part1(inp: str):
    grid = read_input(inp)
    grid = deepcopy(grid)
    beam = Beam(grid, 0, 1j)
    sys.setrecursionlimit(10000)
    try:
        beam.propagate()
    except RecursionError:
        print("RecursionError")

    # ic(grid)
    res = sum(1 for tile in grid.dict.values() if tile.energy_direction)
    # wrong: 1311
    return res


def part2(inp: str):
    grid = read_input(inp)
    sys.setrecursionlimit(10000)

    max_energized = 0
    for r in range(grid.shape[0]):
        new_grid = deepcopy(grid)
        beam = Beam(new_grid, r + 0j, 1j)
        beam.propagate()
        energized = sum(1 for tile in new_grid.dict.values() if tile.energy_direction)
        max_energized = max(max_energized, energized)

        new_grid = deepcopy(grid)
        beam = Beam(new_grid, r + (grid.shape[1] - 1) * 1j, -1j)
        beam.propagate()
        energized = sum(1 for tile in new_grid.dict.values() if tile.energy_direction)
        max_energized = max(max_energized, energized)

    for c in range(grid.shape[1]):
        new_grid = deepcopy(grid)
        beam = Beam(new_grid, c * 1j, 1)
        beam.propagate()
        energized = sum(1 for tile in new_grid.dict.values() if tile.energy_direction)
        max_energized = max(max_energized, energized)

        new_grid = deepcopy(grid)
        beam = Beam(new_grid, (grid.shape[0] - 1) + c * 1j, -1)
        beam.propagate()
        energized = sum(1 for tile in new_grid.dict.values() if tile.energy_direction)
        max_energized = max(max_energized, energized)

    return max_energized
