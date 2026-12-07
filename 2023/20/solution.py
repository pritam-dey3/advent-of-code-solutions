from typing import Literal


class ComModule:
    def __init__(self, name: str):
        self.name = name
        self.sends_to: set[ComModule] = set()
        self.current_pulse: Literal[0, 1] | None = None

    def add_sends_to(self, other: object):
        if not isinstance(other, ComModule):
            raise TypeError(f"Expected ComModule but got {type(other)}")
        self.sends_to.add(other)

    def send(self):
        assert self.current_pulse is not None
        for con in self.sends_to:
            con.recieve(self.current_pulse)

    def recieve(self, pulse: Literal[0,1], from_module: ComModule):
        self.current_pulse


class FlipFlop(ComModule):
    state_is_on: bool = False


def part1(inp: str):
    pass


def part2(inp: str):
    pass
