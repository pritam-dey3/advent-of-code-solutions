class Light:
    def __init__(self, idx: int):
        self.id = idx
        self.connections: set[Light] = set()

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


side_length = 7
actual_grid = [
    [Light(i * side_length + j) for j in range(side_length)] for i in range(side_length)
]

for i, row in enumerate(actual_grid):
    for j, light in enumerate(row):
        print(light.id, end="\t")
        if (i + 1) < side_length:
            light.connect_to(actual_grid[i + 1][j])
        if (j + 1) < side_length:
            light.connect_to(actual_grid[i][j + 1])
    print()

new_test_str = ""
for row in actual_grid:
    for light in row:
        new_test_str += f"{light.id}-{','.join(str(l.id) for l in light.connections)}\n"

with open("2026/6/test.txt", "w") as f:
    f.write(new_test_str[:-1])
