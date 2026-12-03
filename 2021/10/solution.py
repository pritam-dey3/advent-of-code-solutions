from __future__ import annotations

import time
from typing import ClassVar


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    class Char:
        closing_map: ClassVar[dict[str, str]] = {"(": ")", "{": "}", "[": "]", "<": ">"}

        def __init__(self, c: str) -> None:
            self.c = c
            self.is_open = c in ["(", "{", "[", "<"]

        def __gt__(self, other: Char):
            return self.closing_map[self.c] == other.c

    scores: dict[str, int] = {")": 3, "]": 57, "}": 1197, ">": 25137}
    total_score = 0
    chunk_stack: list[Char] = []
    for line in inp_lines:
        for ch in line.strip():
            c = Char(ch)
            if c.is_open:
                chunk_stack.append(c)
                continue
            elif chunk_stack[-1] > c:
                chunk_stack.pop(-1)
            else:
                total_score += scores[c.c]
                break

    print(total_score)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return total_score


def part2(inp: str):
    import numpy as np

    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-2

    class Char:
        closing_map: ClassVar[dict[str, str]] = {"(": ")", "{": "}", "[": "]", "<": ">"}

        def __init__(self, c: str) -> None:
            self.ch = c
            self.is_open = c in self.closing_map
            self.close = self.closing_map[self.ch] if self.is_open else None

        def is_closed_with(self, other: Char):
            return self.close == other.ch

    score_map: dict[str, int] = {")": 1, "]": 2, "}": 3, ">": 4}
    scores: list[int] = []
    for line in inp_lines:
        score = 0
        chunk_stack: list[Char] = []
        error_flag = False
        for ch in line.strip():
            c = Char(ch)
            if c.is_open:
                chunk_stack.append(c)
                continue
            elif chunk_stack[-1].is_closed_with(c):
                chunk_stack.pop(-1)
            else:
                error_flag = True
                break
        if error_flag:
            continue

        for _ in range(len(chunk_stack)):
            c = chunk_stack.pop(-1)
            score = score * 5 + score_map[c.close]

        scores.append(score)

    # print(scores)
    print(np.median(scores))

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return np.median(scores)
