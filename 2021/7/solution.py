import time

import numpy as np


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1
    positions = [int(val) for val in inp_lines[0].strip().split(",")]

    target_pos = np.percentile(positions, 50, method="nearest")

    total_fuel = 0
    for pos in positions:
        n = np.abs(pos - target_pos)
        total_fuel += n * (n + 1) / 2

    print(total_fuel)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return total_fuel


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1
    positions = [int(val) for val in inp_lines[0].strip().split(",")]

    avg = np.mean(positions)
    med = np.median(positions)
    l = int(min(avg, med))
    r = int(max(avg, med))

    least_fuel = np.inf
    for target_pos in range(l, r + 1):
        total_fuel = 0
        for pos in positions:
            n = np.abs(pos - target_pos)
            total_fuel += n * (n + 1) / 2
        least_fuel = min(least_fuel, total_fuel)

    print(least_fuel)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return least_fuel
