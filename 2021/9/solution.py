from __future__ import annotations

import time

import numpy as np


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    matrix_ = np.array([[int(v) for v in line.strip()] for line in inp_lines])
    n_row, n_col = matrix_.shape
    matrix = np.zeros((n_row + 2, n_col + 2))
    matrix.fill(np.inf)

    matrix[1 : n_row + 1, 1 : n_col + 1] = matrix_.astype(int)

    print(matrix.shape, n_row, n_col)
    low_points = []
    for y in range(1, n_row + 1):
        for x in range(1, n_col + 1):
            adjacents = [
                matrix[y, x - 1],
                matrix[y - 1, x],
                matrix[y, x + 1],
                matrix[y + 1, x],
            ]
            if (v := matrix[y, x]) < min(adjacents):
                low_points.append(v)

    print(sum(low_points) + len(low_points))

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return sum(low_points) + len(low_points)


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-2

    matrix_ = np.array([[int(v) for v in line.strip()] for line in inp_lines])
    n_row, n_col = matrix_.shape
    matrix = np.zeros((n_row + 2, n_col + 2))
    matrix.fill(9)

    matrix[1 : n_row + 1, 1 : n_col + 1] = matrix_.astype(int)
    matrix[matrix != 9] = 0

    class Point:
        def __init__(self, x: int, y: int, visited: bool):
            self.x = x
            self.y = y
            self.visited = visited
            self.adjacents: list[Point] = []

        def find_basin(self) -> int:
            if self.visited:
                return 0
            self.visited = True
            size = 1
            for point in self.adjacents:
                if point.visited:
                    continue
                new_size = point.find_basin()
                size += new_size
            return size

        def __hash__(self) -> int:
            return hash((self.x, self.y))

    all_points: list[list[Point]] = [
        [None for _ in range(matrix.shape[1])] for _ in range(matrix.shape[0])
    ]
    for i, row in enumerate(matrix):
        for j, val in enumerate(row):
            all_points[i][j] = Point(x=j, y=i, visited=(val == 9))

    for i, row in enumerate(all_points):
        for j, point in enumerate(row):
            adjacents = []
            for shift_i, shift_j in zip([0, -1, 0, 1], [-1, 0, 1, 0]):
                try:
                    adjacents.append(all_points[i + shift_i][j + shift_j])
                except IndexError:
                    pass
            point.adjacents = adjacents

    basin_sizes: list[int] = []
    for row in all_points:
        for point in row:
            if point.visited:
                continue
            size = point.find_basin()
            basin_sizes.append(size)

    s1, s2, s3 = sorted(basin_sizes)[-3:]
    print(s1, s2, s3)
    print(s1 * s2 * s3)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return s1 * s2 * s3
