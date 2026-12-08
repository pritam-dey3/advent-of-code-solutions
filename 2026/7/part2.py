import re
from random import choice

import numpy as np


class Location:
    def __init__(self, name: str, relations: list[Relation]):
        self.name = name
        self.relations = relations
        self.coord: np.ndarray | None = None

    def look_for_coord(self, path: list[Location]) -> np.ndarray | None:
        if self.coord is None:
            path = path + [self]
            print(path)
            try:
                self.coord = next(
                    coord
                    for coord in [rel.look_for_result(path) for rel in self.relations]
                    if coord is not None
                )
            except StopIteration:
                # print(f"{self} location could not be found")
                pass
        return self.coord

    def __eq__(self, other: object):
        if not isinstance(other, Location):
            raise TypeError(f"Expected Location type but got {type(other)}")
        return self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __repr__(self):
        return self.name


class Relation:
    def look_for_result(self, path: list[Location]) -> np.ndarray | None:
        raise NotImplementedError


class Shift(Relation):
    def __init__(self, from_loc: Location, shift_value: np.ndarray):
        self.from_loc = from_loc
        self.shift_value = shift_value

    def look_for_result(self, path: list[Location]):
        if self.from_loc in path:
            return None

        loc = self.from_loc.look_for_coord(path)

        if isinstance(loc, np.ndarray):
            return loc + self.shift_value
        else:
            return

    def __repr__(self):
        return f"Shift(from_loc={self.from_loc}, shift_value={self.shift_value})"


class InBetween(Relation):
    def __init__(self, left: Location, right: Location):
        self.left = left
        self.right = right

    def look_for_result(self, path: list[Location]):
        if self.left in path or self.right in path:
            return None

        lco = self.left.look_for_coord(path)
        rco = self.right.look_for_coord(path)

        if isinstance(lco, np.ndarray) and isinstance(rco, np.ndarray):
            return 0.5 * (lco + rco)
        else:
            return None

    def __repr__(self):
        return f"InBetween(left={self.left}, right={self.right})"


class ExtremeOf(Relation):
    def __init__(self, mid: Location, other_extreme: Location):
        self.mid = mid
        self.other_extreme = other_extreme

    def look_for_result(self, path: list[Location]):
        if self.mid in path or self.other_extreme in path:
            return None

        mico = self.mid.look_for_coord(path)
        oexco = self.other_extreme.look_for_coord(path)

        if isinstance(mico, np.ndarray) and isinstance(oexco, np.ndarray):
            return 2 * mico - oexco
        else:
            return None

    def __repr__(self):
        return f"ExtremeOf(mid={self.mid}, other_extreme={self.other_extreme}))"


locations: dict[str, Location] = {}


def get_location(name):
    if name not in locations:
        locations[name] = Location(name, [])
    return locations[name]


def setup_shift(left: Location, right: Location, value: np.ndarray):
    left.relations.append(Shift(right, value))
    right.relations.append(Shift(left, -value))


def setup_in_between(mid: Location, left: Location, right: Location):
    mid.relations.append(InBetween(left, right))
    left.relations.append(ExtremeOf(mid, right))
    right.relations.append(ExtremeOf(mid, left))


def solve(inp):

    for line in inp.splitlines():
        _left, instr = line.split(" is ")
        left = get_location(_left)

        if m := re.match(r"at (\d+,\d+)", instr):
            left.coord = np.array([int(v) for v in m.group(1).split(",")])
        elif m := re.match(r"([+-]\d+,[+-]\d+) from (\w+)", instr):
            # print(m.groups())
            shift = np.array([int(v) for v in m.group(1).split(",")])
            right = get_location(m.group(2))
            setup_shift(left, right, shift)
        elif m := re.match(r"between (\w+) and (\w+)", instr):
            first = get_location(m.group(1))
            second = get_location(m.group(2))

            setup_in_between(left, first, second)

        else:
            raise ValueError(f"Unparsable instruction: {instr}")

    prev_count = sum(1 for loc in locations.values() if loc.coord is not None)
    random_loc = "SHOVEL"
    while True:
        _ = locations[random_loc].look_for_coord([])
        coord = locations["X"].look_for_coord([])
        if coord is not None:
            random_loc = choice([loc for loc in locations.values() if loc.coord is None])
            break
        else:
            new_count = sum(1 for loc in locations.values() if loc.coord is not None)
            print(f"{new_count}/{len(locations)}")
            if new_count == prev_count:
                print("BROKEN")
                for loc in locations.values():
                    if loc.coord is None:
                        print(loc)
                break
            else:
                prev_count = new_count

    assert coord is not None
    return ",".join(str(int(v)) for v in coord)
