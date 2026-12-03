from typing import Literal, Final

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


def is_out_of_bound(test: complex, wrt: complex, forest_dim: int):
    if (test.real < 0 or test.real >= forest_dim) or (
        test.imag < 0 or test.imag >= forest_dim
    ):
        return True
    if wrt.real < test.real < forest_dim and 0 <= test.imag < forest_dim:
        return False
    elif test.real < wrt.real:
        return True
    else:
        return test.real < wrt.real


def get_next_trees_from(start_p: complex, forest: ForestType):
    next_trees = []
    forest_dim = len(forest)
    for j in range(int(start_p.imag + 1)):
        for i in range(int(start_p.real) + 1, forest_dim):
            if forest[i][j] == "#":
                next_trees.append(complex(i, j))
    return next_trees


def is_square(start_p: complex, next_p: complex, forest: ForestType) -> bool:
    direction = next_p - start_p
    # print("\n\nstarting with", start_p, " - ", next_p)
    prev_next_p = next_p
    for _ in range(3):
        next_p = direction * 1j + next_p
        # print(next_p)
        if is_out_of_bound(next_p, start_p, len(forest)):
            break
        if forest[int(next_p.real)][int(next_p.imag)] != "#":
            break
        direction = next_p - prev_next_p
        prev_next_p = next_p
        # print(f"{direction=}")
    else:
        if start_p == next_p:
            return True
    return False


def get_squares_pt2_at(forest: ForestType, start_p: complex) -> int:
    counter = 0
    for next_p in get_next_trees_from(start_p, forest):
        if is_square(start_p, next_p, forest):
            counter += 1
    return counter


def part2(inp: str):
    forest = build_forest(inp)
    counter = 0
    for i in range(len(forest)):
        for j in range(len(forest)):
            counter += get_squares_pt2_at(forest, complex(i, j))
            # print(i, j, counter, "\n")
    return counter
