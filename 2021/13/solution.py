import time


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1
    break_pt = inp_lines.index("\n")
    dots: set[tuple[int, ...]] = set()
    instructions: list[tuple[int, int]] = []
    for i, line in enumerate(inp_lines):
        if i < break_pt:
            point = tuple(map(int, line.strip().split(",")))
            dots.add(point)
        elif i > break_pt:
            line = line.replace("fold along ", "")
            dim_, loc_ = line.strip().split("=")
            inst = (0 if dim_ == "x" else 1, int(loc_))
            instructions.append(inst)

    new_dots = dots.copy()
    for dim, loc in instructions:
        for dot in dots:
            if dot[dim] < loc:
                continue
            new_dots.remove(dot)
            new_dot = [0, 0]
            new_dot[1 - dim] = dot[1 - dim]
            new_dot[dim] = dot[dim] - 2 * (dot[dim] - loc)
            new_dots.add(tuple(new_dot))
        dots = new_dots.copy()

    arr = [[0 for _ in range(40)] for _ in range(6)]
    for x, y in dots:
        arr[y][x] = 1

    for row in arr:
        line = ""
        for val in row:
            if val:
                line += "**"
            else:
                line += "  "

        print(line)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")


def part2(inp: str):
    pass
