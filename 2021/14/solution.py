from __future__ import annotations

import re
import time
from collections import defaultdict

import numpy as np


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1
    template = inp_lines.pop(0).strip()
    pat = re.compile(r"(\w+) -> (\w+)")
    rules: dict[str, str] = {}
    for line in inp_lines:
        m = pat.match(line)
        if not m:
            continue
        pair, insert = m.groups()
        rules[pair] = insert

    polymer = template
    n = 10
    for _ in range(n):
        new_polymer = c1 = polymer[0]
        for c2 in polymer[1:]:
            new_polymer += rules[c1 + c2] + c2
            c1 = c2
        polymer = new_polymer

    _val, counts = np.unique(list(polymer), return_counts=True)
    print(max(counts) - min(counts))

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return max(counts) - min(counts)


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-2
    template = inp_lines.pop(0).strip()
    pat = re.compile(r"(\w+) -> (\w+)")
    rules: dict[str, str] = {}
    for line in inp_lines:
        m = pat.match(line)
        if not m:
            continue
        pair, insert = m.groups()
        rules[pair] = insert

    state: dict[str, int] = defaultdict(int)
    elem_freqs: dict[str, int] = defaultdict(int)

    c1 = template[0]
    elem_freqs[c1] += 1
    for c2 in template[1:]:
        elem_freqs[c2] += 1
        state[c1 + c2] += 1
        c1 = c2

    n = 40
    for i in range(n):
        pair_counts = list(state.items())
        next_state: dict[str, int] = defaultdict(int)
        for pair, count in pair_counts:
            left, right = iter(pair)
            middle = rules[pair]
            next_state[left + middle] += count
            next_state[middle + right] += count
            elem_freqs[middle] += count
        state = next_state.copy()

    M = max(elem_freqs.values())
    m_ = min(elem_freqs.values())
    print(M - m_)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return M - m_
