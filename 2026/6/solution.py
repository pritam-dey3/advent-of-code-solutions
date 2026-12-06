import numpy as np


class Light:
    def __init__(self, idx: int):
        self.id = idx
        self.connections: set[Light] = set()
        self.coordinate: tuple[int, int] | None = None

    def __eq__(self, other: object):
        if not isinstance(other, Light):
            raise TypeError(f"expected type Light but got {type(other)}")
        return self.id == other.id

    def __hash__(self):
        return self.id

    def connect_to(self, other: object):
        if not isinstance(other, Light):
            raise TypeError(f"expected type Light but got {type(other)}")
        self.connections.add(other)
        other.connections.add(self)

    def is_corner(self):
        return len(self.connections) == 2

    def is_edge(self):
        return len(self.connections) == 3

    def is_inside(self):
        return len(self.connections) == 4


def get_lights(inp: str) -> dict[str, Light]:
    lights: dict[str, Light] = {}

    for line in inp.splitlines():
        from_id, to_ids = line.split("-")
        if from_id in lights:
            from_light = lights[from_id]
        else:
            from_light = Light(int(from_id))
            lights[from_id] = from_light

        for to_id in to_ids.split(","):
            if to_id in lights:
                from_light.connect_to(lights[to_id])
            else:
                to_light = Light(int(to_id))
                lights[to_id] = to_light
                from_light.connect_to(to_light)
    return lights


def run_towards_other_corner(prev: Light, current: Light, distance: int):
    distance += 1
    next_light = next(
        light
        for light in current.connections
        if not light.is_inside() and light != prev
    )
    if next_light.is_corner():
        # print("Other Corner", next_light.id)
        return distance
    return run_towards_other_corner(current, next_light, distance)


def run_towards_middle(p1: Light, p2: Light, p3: Light, p4: Light, depth: int):
    """Light arrangement:
    p1--p2--p3
        |
        p4
    """
    # print([l.id for l in [p1, p2, p3, p4]])
    if depth == 0:
        return p4

    new_p2 = p4
    new_p1 = next(
        light for light in p4.connections if p1 in light.connections and light != p2
    )
    new_p3 = next(
        light for light in p4.connections if p3 in light.connections and light != p2
    )
    new_p4 = (p4.connections - {new_p1, p2, new_p3}).pop()
    return run_towards_middle(new_p1, new_p2, new_p3, new_p4, depth - 1)


def part1(inp: str):
    lights = get_lights(inp)

    # for light in lights.values():
    #     print(f"{light.id} -> {",".join(str(con.id) for con in light.connections)}")

    corner = next(light for light in lights.values() if light.is_corner())
    # print(f"{corner.id=}")

    # print("Corner", corner.id)
    side_length = run_towards_other_corner(
        corner, next(light for light in corner.connections if light.is_edge()), 1
    )

    assert side_length % 2 == 0
    travel_dist = side_length // 2

    prev = corner
    current = next(light for light in prev.connections if light.is_edge())
    for _ in range(travel_dist - 1):
        new = next(
            light for light in current.connections if light.is_edge() and light != prev
        )
        prev = current
        current = new
        # print(current.id)

    mid = current
    # print(f"{mid.id=}")

    # print("Middle edge: ", mid.id)
    p4 = next(light for light in mid.connections if light.is_inside())
    p1 = (mid.connections - {p4}).pop()
    p3 = (mid.connections - {p4, p1}).pop()

    center = run_towards_middle(p1, mid, p3, p4, depth=travel_dist - 1)
    return center.id


def create_space_mat(*values: np.ndarray) -> np.ndarray:
    stack = np.stack(values)
    return np.vstack([np.ones(3), stack.T])


def part2(inp: str):
    lights = get_lights(inp)

    corner = next(light for light in lights.values() if light.is_corner())
    side_length = (
        run_towards_other_corner(
            corner, next(light for light in corner.connections if light.is_edge()), 1
        )
        + 1
    )

    corner.coordinate = (0, 0)

    prev = corner
    curr = next(l for l in corner.connections)

    grid: list[list[Light]] = [[corner]]

    # --------- top edge ---------- #
    for col in range(1, side_length):
        curr.coordinate = 0, col
        grid[0].append(curr)

        new = next(l for l in curr.connections if not l.is_inside() and l != prev)
        prev = curr
        curr = new

    # --------- below ---------- #
    next_corner = next(l for l in corner.connections if l not in grid[0])
    next_light = next_corner

    for row in range(side_length - 1):
        # print("\t".join(str(l.id) for l in grid[row]))
        grid.append([])
        for col, light in enumerate(grid[row]):
            next_light = next(l for l in light.connections if l.coordinate is None)
            next_light.coordinate = row + 1, col
            grid[row + 1].append(next_light)

    one = np.array(lights["1"].coordinate)
    two = np.array(lights["2"].coordinate)
    three = np.array(lights["3"].coordinate)

    if not "2026" in lights:
        target_one = np.array([11, 20])
        target_two = np.array([10, 22])
        target_three = np.array([12, 20])
        select = np.array(lights["7"].coordinate)
    else:
        target_one = np.array([47, 30])
        target_two = np.array([29, 59])
        target_three = np.array([56, 35])
        select = np.array(lights["2026"].coordinate)

    u = create_space_mat(one, two, three)
    v = create_space_mat(target_one, target_two, target_three)

    print(np.round(v @ np.linalg.inv(u)))

    target_select = v @ np.linalg.inv(u) @ np.hstack([1, select])
    print(target_select)

    return ",".join(str(int(v)) for v in target_select[1:])
