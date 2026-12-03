import re
import time

import numpy as np


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    walls: dict[int, int] = {}
    pat = re.compile(r"(\d+)\: (\d+)")
    for line in inp_lines:
        m = pat.match(line)
        depth, range_ = map(int, m.groups())
        walls[depth] = range_

    severity = 0
    for ps in range(max(walls) + 1):
        try:
            wall_range = walls[ps]
        except KeyError:
            continue
        n = 2 * (wall_range - 1)
        if abs(abs(n // 2 - ps % n) - n // 2) == 0:
            severity += ps * wall_range

    return severity


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start = time.time()
    walls: dict[int, int] = {}
    pat = re.compile(r"(\d+)\: (\d+)")
    for line in inp_lines:
        m = pat.match(line)
        depth, range_ = map(int, m.groups())
        walls[depth] = range_

    scanner_locations: list[int] = []
    for depth, wall_range in walls.items():
        ps = depth
        n = 2 * (wall_range - 1)
        location = abs(abs(n // 2 - ps % n) - n // 2)
        scanner_locations.append(location)

    print(scanner_locations)
    print(np.lcm.reduce(scanner_locations))
    print(f"finished in {time.time() - start} secs")

    return np.lcm.reduce(scanner_locations)
