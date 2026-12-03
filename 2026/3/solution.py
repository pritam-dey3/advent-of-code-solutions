from typing import Literal

ForestType = list[list[Literal[".", "#"]]]


def build_forest(inp: str) -> ForestType:
    forest = []
    for line in inp.splitlines():
        forest.append(list(line))
    # pyrefly: ignore [bad-return]
    return forest


def show_forest(forest: ForestType):
    for row in forest:
        for tree in row:
            print(tree, end=" ")
        print("\n")


def get_squares_at(forest: ForestType, row: int, col: int):
    if forest[row][col] != "#":
        return 0

    tree_idxs_right = [
        idx for idx in range(col + 1, len(forest)) if forest[row][idx] == "#"
    ]
    # print(tree_idxs_right)
    counter = 0
    for idx in tree_idxs_right:
        next_idx = idx - col + row
        if next_idx >= len(forest):
            break
        if forest[next_idx][col] == "#" and forest[next_idx][idx] == "#":
            counter += 1
        # print("found ", (next_idx, idx), end=" ")

    return counter


def part1(inp: str):
    forest = build_forest(inp)
    counter = 0
    for i in range(len(forest)):
        for j in range(len(forest)):
            counter += get_squares_at(forest, i, j)
            # print(i, j, counter, "\n")
    return counter


def is_square(start_p: complex, next_p: complex, remaining: list[complex]) -> bool:
    direction = next_p - start_p
    # print("\n\nstarting with", start_p, " - ", next_p)
    prev_next_p = next_p
    for _ in range(2):
        next_p = direction * 1j + next_p
        # print(next_p)
        if next_p not in remaining:
            return False
        direction = next_p - prev_next_p
        prev_next_p = next_p
    return True


def part2(inp: str):
    lines = inp.splitlines()
    all_trees = [
        complex(i, j)
        for i, line in enumerate(lines)
        for j, v in enumerate(line)
        if v == "#"
    ]
    counter = 0
    for i, tree in enumerate(all_trees):
        remaining = all_trees[i:]
        max_side = min(len(lines), len(lines) - tree.real)
        for next_p in remaining[1:]:
            if next_p.imag > tree.imag:
                continue
            if abs(next_p - tree) > max_side:
                continue
            if is_square(tree, next_p, remaining):
                counter += 1
        # print(tree)
        # print(i, j, counter, "\n")
    return counter
