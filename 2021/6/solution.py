import time

import numpy as np


def part1(inp: str):
    pass


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-2

    initial_timers = [int(val) for val in inp_lines[0].strip().split(",")]
    n = int(1e6)

    day_left_x_timer = np.zeros(shape=(n, 9))
    day_left_x_timer[0, :] = 1

    for day_left in range(1, n):
        for timer in range(9):
            reproduction_days = range(timer, day_left, 7)
            family_size = 1 + sum([
                day_left_x_timer[day_left - day - 1, 8] for day in reproduction_days
            ])
            day_left_x_timer[day_left, timer] = family_size

    total_size = 0
    for timer in initial_timers:
        total_size += day_left_x_timer[255, timer - 1]

    print(total_size)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return total_size
