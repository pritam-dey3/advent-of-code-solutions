from __future__ import annotations

import time


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1
    grid = [[int(val) for val in line.strip()] for line in inp_lines]

    class Dumbo:
        def __init__(self, energy: int) -> None:
            self._energy = energy
            self.flashed = False
            self.nbrs: list[Dumbo] = []

        @property
        def energy(self):
            return self._energy

        @energy.setter
        def energy(self, val: int):
            if self.flashed:
                return
            self._energy = val
            if val == 10:
                self.flashed = True
                for nbr in self.nbrs:
                    if not nbr.flashed:
                        nbr.energy += 1

    all_dumbos: list[list[Dumbo]] = [
        [None for _ in range(len(grid[0]))] for _ in range(len(grid))
    ]

    for i, row in enumerate(grid):
        for j, energy in enumerate(row):
            all_dumbos[i][j] = Dumbo(energy=energy)

    nbr_shifts = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for i, row in enumerate(all_dumbos):
        for j, dumbo in enumerate(row):
            nbrs = []
            for i_shift, j_shift in nbr_shifts:
                nbr_i = i + i_shift
                nbr_j = j + j_shift
                if (0 <= nbr_i < len(all_dumbos)) and (0 <= nbr_j < len(all_dumbos)):
                    nbrs.append(all_dumbos[nbr_i][nbr_j])
            dumbo.nbrs = nbrs

    steps = 100
    total_flashes = 0
    for i in range(steps):
        for row in all_dumbos:
            for dumbo in row:
                dumbo.energy += 1
        for row in all_dumbos:
            for dumbo in row:
                if dumbo.flashed:
                    total_flashes += 1
                    dumbo.flashed = False
                    dumbo.energy = 0

    print(total_flashes)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return total_flashes


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-2
    grid = [[int(val) for val in line.strip()] for line in inp_lines]

    class Dumbo:
        def __init__(self, energy: int) -> None:
            self._energy = energy
            self.flashed = False
            self.nbrs: list[Dumbo] = []

        @property
        def energy(self):
            return self._energy

        @energy.setter
        def energy(self, val: int):
            if self.flashed:
                return
            self._energy = val
            if val == 10:
                self.flashed = True
                for nbr in self.nbrs:
                    if not nbr.flashed:
                        nbr.energy += 1

    all_dumbos: list[list[Dumbo]] = [
        [None for _ in range(len(grid[0]))] for _ in range(len(grid))
    ]

    for i, row in enumerate(grid):
        for j, energy in enumerate(row):
            all_dumbos[i][j] = Dumbo(energy=energy)

    nbr_shifts = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for i, row in enumerate(all_dumbos):
        for j, dumbo in enumerate(row):
            nbrs = []
            for i_shift, j_shift in nbr_shifts:
                nbr_i = i + i_shift
                nbr_j = j + j_shift
                if (0 <= nbr_i < len(all_dumbos)) and (0 <= nbr_j < len(all_dumbos)):
                    nbrs.append(all_dumbos[nbr_i][nbr_j])
            dumbo.nbrs = nbrs

    step = 0
    while True:
        total_flashes = 0
        step += 1
        for row in all_dumbos:
            for dumbo in row:
                dumbo.energy += 1
        for row in all_dumbos:
            for dumbo in row:
                if dumbo.flashed:
                    total_flashes += 1
                    dumbo.flashed = False
                    dumbo.energy = 0
        if total_flashes == 100:
            break

    print(step)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return step
