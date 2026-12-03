from __future__ import annotations

import re
import time
from collections import defaultdict
from collections.abc import Sequence
from copy import copy


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    class Cave:
        def __init__(self, name: str) -> None:
            self.name = name
            self.is_small = bool(re.match(r"[a-z]+", name))
            self.connected_caves: list[Cave] = []

        def find_path(self, progress: list[Cave]) -> list[list[Cave]]:
            progress.append(self)
            paths = []
            for cave in self.connected_caves:
                new_path = copy(progress)
                if cave.name == "start" or cave.is_small and cave in progress:
                    continue
                elif cave.name == "end":
                    paths.append(new_path + [cave])
                for path in cave.find_path(new_path):
                    if "end" in path:
                        paths.append(path)
            return paths

        def __eq__(self, other) -> bool:
            if isinstance(other, Cave):
                return self.name == other.name
            elif isinstance(other, str):
                return self.name == other
            else:
                return False

        def __hash__(self):
            return hash(self.name)

        def connect(self, other: Cave):
            self.connected_caves.append(other)
            other.connected_caves.append(self)

        def __repr__(self) -> str:
            return self.name

    pat = re.compile(r"(\w+)-(\w+)")
    caves: dict[str, Cave] = {}
    for line in inp_lines:
        lhc, rhc = pat.match(line.strip()).groups()
        if lhc not in caves:
            caves[lhc] = Cave(lhc)
        if rhc not in caves:
            caves[rhc] = Cave(rhc)
        caves[lhc].connect(caves[rhc])

    paths = caves["start"].find_path([])
    print(len(paths))

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return len(paths)


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-2

    class CavePath(Sequence):
        def __init__(self):
            self.caves: list[Cave] = []
            self.visits: dict[Cave, int] = defaultdict(int)
            self.ends = False

        def __getitem__(self, key):
            return self.caves[key]

        def __len__(self) -> int:
            return len(self.caves)

        def __repr__(self) -> str:
            return self.caves.__repr__()

        def add(self, cave: Cave):
            new = CavePath()
            new.caves = self.caves + [cave]
            new.visits = copy(self.visits)
            if cave.name == "end":
                new.ends = True
            new.visits[cave] += 1
            return new

    class Cave:
        def __init__(self, name: str) -> None:
            self.name = name
            self.is_small = bool(re.match(r"[a-z]+", name))
            self.connected_caves: list[Cave] = []

        def find_path(self, progress: CavePath) -> list[CavePath]:
            new_path = progress.add(self)
            if self.name == "end":
                return [new_path]
            paths = []
            for cave in self.connected_caves:
                if cave.name == "start" or not self.should_visit(cave, new_path):
                    continue
                for path in cave.find_path(new_path):
                    if path.ends:
                        paths.append(path)
            return paths

        def should_visit(self, next_cave: Cave, progress: CavePath):
            if (
                not next_cave.is_small
                or next_cave.name == "end"
                or progress.visits[next_cave] == 0
            ):
                return True
            max_small_visit = -1
            for cave, visits in progress.visits.items():
                if not cave.is_small:
                    continue
                max_small_visit = max(max_small_visit, visits)
            return max_small_visit < 2

        def __hash__(self):
            return hash(self.name)

        def connect(self, other: Cave):
            self.connected_caves.append(other)
            other.connected_caves.append(self)

        def __repr__(self) -> str:
            return self.name

    pat = re.compile(r"(\w+)-(\w+)")
    caves: dict[str, Cave] = {}
    for line in inp_lines:
        lhc, rhc = pat.match(line.strip()).groups()
        if lhc not in caves:
            caves[lhc] = Cave(lhc)
        if rhc not in caves:
            caves[rhc] = Cave(rhc)
        caves[lhc].connect(caves[rhc])

    paths = caves["start"].find_path(CavePath())
    print(len(paths))

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return len(paths)
