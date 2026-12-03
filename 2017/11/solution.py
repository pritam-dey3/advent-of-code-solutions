import numpy as np


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    directions = inp_lines[0].strip().split(",")

    y = ne = nw = 0

    for direction in directions:
        match direction:
            case "n":
                y += 1
            case "s":
                y -= 1

            case "ne":
                ne += 1
            case "sw":
                ne -= 1

            case "nw":
                nw += 1
            case "se":
                nw -= 1

    medn = np.median([0, y + ne, y + nw])
    min_steps = abs(medn) + abs(y + ne - medn) + abs(nw + y - medn)

    return min_steps


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    directions = inp_lines[0].strip().split(",")

    y = ne = nw = 0

    furthest = -1
    for direction in directions:
        match direction:
            case "n":
                y += 1
            case "s":
                y -= 1

            case "ne":
                ne += 1
            case "sw":
                ne -= 1

            case "nw":
                nw += 1
            case "se":
                nw -= 1

        medn = np.median([0, y + ne, y + nw])
        min_steps = abs(medn) + abs(y + ne - medn) + abs(nw + y - medn)

        furthest = max(furthest, min_steps)

    return furthest
