from collections import defaultdict
from itertools import cycle

waypoints = cycle("roygbv")


def part1(inp: str):
    distance = 0
    next_wp = next(waypoints)
    for p in inp:
        # print(p ,distance)
        if p == next_wp:
            distance += 6
            continue
        while p != next_wp:
            distance += 1
            next_wp = next(waypoints)

    return distance


def part2(inp: str):
    counts = defaultdict(int)
    for p in inp:
        counts[p] += 1

    new_program = ""
    for p in "rvbgyo":
        if p in counts:
            new_program += p * counts[p]
    # print(new_program)
    return part1(new_program)
