import numpy as np
from knot_hash import knot_hash


def part1(inp: str):
    inp = inp.strip()

    grid = np.ndarray(shape=(128, 128))
    for n in range(128):
        grid[n, :] = list(map(int, knot_hash(f"{inp}-{n}")))

    return np.sum(grid)


def part2(inp: str):
    # The original part_2.py for this day was saved incomplete (it ends in the
    # middle of a method definition), so only the fragment below survived:
    #
    # import numpy as np
    #
    # from knot_hash import knot_hash
    #
    # inp = "amgozmfv"
    #
    # grid = np.ndarray(shape=(128, 128))
    # for n in range(128):
    #     grid[n, :] = list(map(int, knot_hash(f"{inp}-{n}")))
    #
    #
    # class Square:
    #     def __init__(self, x: int, y: int, used: bool) -> None:
    #         self.x = x
    #         self.y = y
    #         self.used = used
    #         self.visited = False
    #
    #     def
    pass
