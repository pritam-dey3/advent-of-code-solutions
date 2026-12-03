from __future__ import annotations

import re


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    class Programme:
        all_: dict[int, Programme] = {}  # noqa: RUF012
        direct_conn: set[Programme]

        def __new__(cls: type[Programme], p_id: str):
            p_id = int(p_id)
            if p_id not in cls.all_:
                obj = super().__new__(cls)
                obj.direct_conn = set()
                cls.all_[p_id] = obj
            return cls.all_[p_id]

        def __init__(self, p_id) -> None:
            self.id = int(p_id)
            self.visited = False

        def __or__(self, other) -> None | Programme:
            if not isinstance(other, Programme):
                return None
            self.direct_conn.add(other)
            other.direct_conn.add(self)
            return self

        def count_connections(self):
            total = 0
            if self.visited:
                return total
            self.visited = True
            total += 1
            for p in self.direct_conn:
                total += p.count_connections()
            return total

        def __hash__(self) -> int:
            return hash(self.id)

        def __repr__(self):
            return f"Program: {self.id}"

    pat = re.compile(r"(\d+) <-> ([\d\,\s]+)")
    for line in inp_lines:
        m = pat.match(line)
        lhp = Programme(m.group(1))
        rhps = [Programme(val) for val in m.group(2).split(", ")]

        for rhp in rhps:
            lhp |= rhp

    zero = Programme.all_[0]

    return zero.count_connections()


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    class Programme:
        all_: dict[int, Programme] = {}  # noqa: RUF012
        direct_conn: set[Programme]

        def __new__(cls: type[Programme], p_id: str):
            p_id = int(p_id)
            if p_id not in cls.all_:
                obj = super().__new__(cls)
                obj.direct_conn = set()
                cls.all_[p_id] = obj
            return cls.all_[p_id]

        def __init__(self, p_id) -> None:
            self.id = int(p_id)
            self.visited = False

        def __or__(self, other) -> None | Programme:
            if not isinstance(other, Programme):
                return None
            self.direct_conn.add(other)
            other.direct_conn.add(self)
            return self

        def count_connections(self):
            total = 0
            if self.visited:
                return total
            self.visited = True
            total += 1
            for p in self.direct_conn:
                total += p.count_connections()
            return total

        def __hash__(self) -> int:
            return hash(self.id)

        def __repr__(self):
            return f"Program: {self.id}"

    pat = re.compile(r"(\d+) <-> ([\d\,\s]+)")
    for line in inp_lines:
        m = pat.match(line)
        lhp = Programme(m.group(1))
        rhps = [Programme(val) for val in m.group(2).split(", ")]

        for rhp in rhps:
            lhp |= rhp

    # Programme.all_[0]

    groups: list[int] = []
    for p in Programme.all_.values():
        if p.visited:
            continue
        groups.append(p.count_connections())

    return len(groups)
