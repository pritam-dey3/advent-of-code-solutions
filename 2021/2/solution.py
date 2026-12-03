import re
import time


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    forward = [re.search(r"forward (\d+)", line) for line in inp_lines]
    forward = [int(num.group(1)) for num in forward if num]

    up = [re.search(r"up (\d+)", line) for line in inp_lines]
    up = [int(num.group(1)) for num in up if num]

    down = [re.search(r"down (\d+)", line) for line in inp_lines]
    down = [int(num.group(1)) for num in down if num]

    total_forward = sum(forward)
    total_down = sum(down) - sum(up)

    print(total_forward, total_down)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return total_down * total_forward


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-2

    horizontal = 0
    depth = 0
    aim = 0
    for move in inp_lines:
        forward = re.search(r"forward (\d+)", move)
        up = re.search(r"up (\d+)", move)
        down = re.search(r"down (\d+)", move)

        if forward:
            forward = int(forward.group(1))
            horizontal += forward
            depth += aim * forward
        elif up:
            up = int(up.group(1))
            aim -= up
        elif down:
            down = int(down.group(1))
            aim += down

    print(horizontal, depth, aim)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return horizontal * depth
