from __future__ import annotations

import heapq

from grids import Cell, Grid


def part1(inp: str):
    class Block(Cell):
        def __init__(self, loc: complex, value: int) -> None:
            super().__init__(loc)
            self.value = value
            self.best_path: dict[tuple[complex, ...], Path] = {}

        def __eq__(self, other) -> bool:
            if isinstance(other, Block):
                return self.loc == other.loc
            raise TypeError(f"Cannot compare Block with {type(other)}")

        def __repr__(self) -> str:
            return f" ({self.loc.real}, {self.loc.imag}) "

    InputType = Grid[Block]

    def read_input(inp: str) -> InputType:
        blocks = []
        lines = inp.splitlines(keepends=True)

        for i, line in enumerate(lines):
            row = []
            for j, c in enumerate(line.strip()):
                row.append(Block(i + j * 1j, int(c)))
            blocks.append(row)

        return Grid.from_2d_array(blocks)

    class Path:
        def __init__(
            self,
            blocks: list[Block],
            direction_history: tuple[complex, ...] = (),
            cost: float | None = None,
        ) -> None:
            self.blocks = blocks
            self.cost = sum(block.value for block in blocks) if not cost else cost
            self.direction_history = direction_history

        def add(self, block: Block) -> Path:
            direction = block.loc - self.blocks[-1].loc

            if direction not in self.direction_history:
                direction_history = (direction,)
            else:
                direction_history = tuple(self.direction_history) + (direction,)
            assert len(self.direction_history) <= 3, "direction history is too long"

            blocks = self.blocks + [block]
            cost = self.cost + block.value
            new_path = Path(blocks, direction_history, cost=cost)

            last_best_path = block.best_path.get(direction_history)
            if last_best_path is None or new_path.cost < last_best_path.cost:
                block.best_path[direction_history] = new_path
                return new_path
            else:
                raise PermissionError("Path is not better than the best path")

        def extend(self) -> list[Path]:
            new_paths = []
            for direction in [1, 1j, -1, -1j]:
                try:
                    next_block = self.blocks[-1].go(direction)
                except KeyError:
                    continue
                if (
                    self.direction_history
                    and self.direction_history[-1] == -direction
                    or next_block in self.blocks
                    or (
                        direction in self.direction_history
                        and len(self.direction_history) == 3
                    )
                ):
                    continue
                try:
                    new_paths.append(self.add(next_block))
                except PermissionError, AssertionError:
                    continue
            return new_paths

        def __lt__(self, other: Path) -> bool:
            if isinstance(other, Path):
                return self.cost < other.cost
            else:
                raise TypeError(f"Cannot compare Path with {type(other)}")

        def __eq__(self, other: object) -> bool:
            if not isinstance(other, Path):
                raise TypeError(f"Cannot compare Path with {type(other)}")
            if len(self.blocks) != len(other.blocks):
                return False
            return all(
                self.blocks[i] == other.blocks[i] for i in range(len(self.blocks))
            )

        def __repr__(self) -> str:
            return f"Path({self.blocks}, {self.cost})"

    def a_star(start: Block, end: Block) -> Path:
        all_paths: list[Path] = [Path([start])]
        heapq.heapify(all_paths)
        while all_paths:
            current_path = heapq.heappop(all_paths)
            if end in current_path.blocks:
                return current_path
            all_paths.extend(current_path.extend())
            # ic(len(all_paths))
        raise ValueError("No path found")

    grid = read_input(inp)
    start = grid[0]
    end = grid[grid.shape[0] - 1 + (grid.shape[1] - 1) * 1j]
    path = a_star(start, end)
    # ic(path)
    # Too High: 1075
    return path.cost - start.value


def part2(inp: str):
    class Block(Cell):
        def __init__(self, loc: complex, value: int) -> None:
            super().__init__(loc)
            self.value = value
            self.best_path: dict[tuple[complex, ...], Path] = {}
            self.distance_from_goal: float = -100

        def __eq__(self, other) -> bool:
            if isinstance(other, Block):
                return self.loc == other.loc
            raise TypeError(f"Cannot compare Block with {type(other)}")

        def __repr__(self) -> str:
            return f" ({self.loc.real}, {self.loc.imag}) "

    InputType = Grid[Block]

    def read_input(inp: str) -> InputType:
        blocks: list[list[Block]] = []
        lines = inp.splitlines(keepends=True)

        for i, line in enumerate(lines):
            row = []
            for j, c in enumerate(line.strip()):
                row.append(Block(i + j * 1j, int(c)))
            blocks.append(row)

        grid = Grid.from_2d_array(blocks)
        for block in grid.dict.values():
            block.distance_from_goal = abs(
                block.loc - (grid.shape[0] - 1 + (grid.shape[1] - 1) * 1j)
            )

        return grid

    class Path:
        def __init__(
            self,
            blocks: list[Block],
            direction_history: tuple[complex, ...] = (),
            cost: float | None = None,
        ) -> None:
            self.blocks = blocks
            self.cost = sum(block.value for block in blocks) if not cost else cost
            self.direction_history = direction_history

        def add(self, block: Block) -> Path:
            direction = block.loc - self.blocks[-1].loc

            if direction not in self.direction_history:
                direction_history = (direction,)
            else:
                direction_history = tuple(self.direction_history) + (direction,)

            blocks = self.blocks + [block]
            cost = self.cost + block.value
            new_path = Path(blocks, direction_history, cost=cost)

            last_best_path = block.best_path.get(direction_history)
            if last_best_path is None or new_path.cost < last_best_path.cost:
                block.best_path[direction_history] = new_path
                return new_path
            else:
                raise PermissionError("Path is not better than the best path")

        def extend(self) -> list[Path]:
            new_paths = []
            for direction in [1, 1j, -1, -1j]:
                try:
                    next_block = self.blocks[-1].go(direction)
                except KeyError:
                    continue
                if (
                    self.direction_history
                    and self.direction_history[-1] == -direction
                    or next_block in self.blocks
                    or (
                        direction in self.direction_history
                        and len(self.direction_history) == 10
                    )
                ):
                    continue
                try:
                    if direction not in self.direction_history:
                        new_path = self.add(next_block)
                        new_path = new_path.add(new_path.blocks[-1].go(direction))
                        new_path = new_path.add(new_path.blocks[-1].go(direction))
                        new_path = new_path.add(new_path.blocks[-1].go(direction))
                        new_paths.append(new_path)
                    else:
                        new_paths.append(self.add(next_block))
                except PermissionError, KeyError:
                    continue
            return new_paths

        def __lt__(self, other: Path) -> bool:
            if isinstance(other, Path):
                return self.cost < other.cost
            else:
                raise TypeError(f"Cannot compare Path with {type(other)}")

        def __eq__(self, other: object) -> bool:
            if not isinstance(other, Path):
                raise TypeError(f"Cannot compare Path with {type(other)}")
            if len(self.blocks) != len(other.blocks):
                return False
            return all(
                self.blocks[i] == other.blocks[i] for i in range(len(self.blocks))
            )

        def __repr__(self) -> str:
            return f"Path({self.blocks}, {self.cost})"

    def a_star(start: Block, end: Block) -> Path:
        solutions: list[Path] = []
        all_paths: list[Path] = [Path([start])]
        heapq.heapify(all_paths)
        while all_paths:
            current_path = heapq.heappop(all_paths)
            if end in current_path.blocks and len(current_path.direction_history) >= 4:
                solutions.append(current_path)
                continue
            all_paths.extend(current_path.extend())
            # ic((all_paths))
        return min(solutions)

    grid = read_input(inp)
    start = grid[0]
    end = grid[grid.shape[0] - 1 + (grid.shape[1] - 1) * 1j]
    path = a_star(start, end)
    # ic(path.blocks)
    # ic(path)
    # Too High: 1075
    return path.cost - start.value
