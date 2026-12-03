from __future__ import annotations

from collections.abc import Sequence
from typing import Self


class Cell:
    def __init__(self, loc: complex) -> None:
        self.loc = loc
        self.grid: Grid[Self] | None = None

    def go(self, direction: complex) -> Self:
        assert self.grid is not None
        return self.grid.go(direction, self)


class Grid[T: Cell]:
    def __init__(self, dict_: dict[complex, T], array: Sequence[Sequence[T]]) -> None:
        self.dict = dict_
        self.array = array
        if array:
            self.shape = (len(array), len(array[0]))
        else:
            self.shape = (0, 0)

    def go(self, direction: complex, from_: T) -> T:
        return self.dict[from_.loc + direction]

    def go_up(self, from_: T) -> T:
        return self.dict[from_.loc - 1j]

    def go_down(self, from_: T) -> T:
        return self.dict[from_.loc + 1j]

    def go_left(self, from_: T) -> T:
        return self.dict[from_.loc - 1]

    def go_right(self, from_: T) -> T:
        return self.dict[from_.loc + 1]

    def get_neighbors(self, from_: T) -> list[T]:
        return [
            self.go_up(from_),
            self.go_down(from_),
            self.go_left(from_),
            self.go_right(from_),
        ]

    def __repr__(self) -> str:
        string = ""
        for i in range(self.shape[0]):
            for j in range(self.shape[1]):
                string += str(self[i + j * 1j])
            string += "\n"
        return string

    def __getitem__(self, loc: complex) -> T:
        return self.dict[loc]

    def __setitem__(self, loc: complex, value: T) -> None:
        self.dict[loc] = value

    def add(self, value: T) -> None:
        self.dict[value.loc] = value
        value.grid = self

    @staticmethod
    def from_2d_array(arr: Sequence[Sequence[T]]) -> Grid[T]:
        grid = Grid({}, arr)
        for row in arr:
            for val in row:
                grid[val.loc] = val
                val.grid = grid
        return grid
