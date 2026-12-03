import re
import time
from collections import defaultdict


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    def get_points_between(p1, p2):
        if p2 > p1:
            return range(p1, p2 + 1)
        elif p1 > p2:
            return range(p1, p2 - 1, -1)
        else:
            return [p1]

    def get_line(inp_line):
        m = re.match(r"(\d+),(\d+)\s->\s(\d+),(\d+)", inp_line)
        x1, y1, x2, y2 = [int(val) for val in m.groups()]
        if x1 == x2:
            y_list = get_points_between(y1, y2)
            points = [(x1, y) for y in y_list]
        elif y1 == y2:
            x_list = get_points_between(x1, x2)
            points = [(x, y1) for x in x_list]
        else:
            x_list = get_points_between(x1, x2)
            y_list = get_points_between(y1, y2)
            points = zip(x_list, y_list)
        return points

    point_freqs: dict[tuple, int] = defaultdict(int)
    for line in inp_lines:
        points = get_line(line)
        for point in points:
            point_freqs[point] += 1

    danger_points = [point for point, freq in point_freqs.items() if freq > 1]

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return len(danger_points)


def part2(inp: str):
    pass
