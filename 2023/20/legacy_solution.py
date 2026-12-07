from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from typing import Literal

from icecream import ic  # type: ignore


class Module:
    def __init__(self, name: str) -> None:
        self.name = name
        self.connected_recievers: list[Module] = []
        self.connected_senders: list[Module] = []
        self.last_signal: Literal[0, 1] | None = None

    @property
    def signal(self) -> Literal[0, 1] | None:
        raise NotImplementedError

    def update_state(self, sender: Module, value: Literal[0, 1]):
        raise NotImplementedError

    def recieve(self, sender: Module, value: Literal[0, 1]) -> None:
        self.update_state(sender, value)
        self.last_signal = value

    def send(self) -> tuple[list[Module], list[Literal[0, 1]]]:
        if self.signal is None:
            return [], []
        pulses = []
        recievers = []
        for module in self.connected_recievers:
            module.recieve(self, self.signal)
            pulses.append(self.signal)
            if isinstance(module, FlipFlop) and self.signal == 1:
                continue
            recievers.append(module)
        return recievers, pulses

    def __repr__(self) -> str:
        return self.name

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Module):
            return self.name == other.name
        else:
            raise TypeError(f"Cannot compare Module with {type(other)}")


class Broadcaster(Module):
    @property
    def signal(self) -> Literal[0, 1]:
        return 0


class FlipFlop(Module):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.state: Literal[0, 1] = 0

    @property
    def signal(self) -> Literal[0, 1] | None:
        return self.state

    def update_state(self, sender: Module, value: Literal[0, 1]):
        if value == 0:
            self.state = 1 if self.state == 0 else 0


class Conjunciton(Module):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.state: dict[str, Literal[0, 1]] = {}

    @property
    def signal(self) -> Literal[0, 1]:
        return 0 if all(self.state.values()) else 1

    def update_state(self, sender: Module, value: Literal[0, 1]):
        self.state[sender.name] = value


class Output(Module):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.n_high = 0
        self.n_low = 0

    def update_state(self, sender: Module, value: Literal[0, 1]):
        if value == 0:
            self.n_low += 1
        else:
            self.n_high += 1

    @property
    def signal(self) -> None:
        return None


InputType = dict[str, Module]


def read_input(inp: str) -> InputType:
    lines = inp.splitlines(keepends=True)

    inp: InputType = {}
    connections: dict[str, tuple[str, list[str]]] = defaultdict(lambda: ("", []))

    for line in lines:
        module_str, connected_modules_str = line.split("->")
        module_type, module_name = module_str[0], module_str[1:].strip()
        connected_module_names = connected_modules_str.strip().split(", ")
        connections[module_name] = (module_type, connected_module_names)

    for mod_name, (mod_type, _) in connections.items():
        match mod_type:
            case "b":
                inp[mod_name] = Broadcaster(mod_name)
            case "%":
                inp[mod_name] = FlipFlop(mod_name)
            case "&":
                inp[mod_name] = Conjunciton(mod_name)
            case _:
                raise ValueError(f"Invalid module type: {mod_type}")

    for mod_name, (_, connected_module_names) in connections.items():
        for connected_module_name in connected_module_names:
            if connected_module_name not in connections:
                inp[connected_module_name] = Output(connected_module_name)
            inp[mod_name].connected_recievers.append(inp[connected_module_name])
            inp[connected_module_name].connected_senders.append(inp[mod_name])

    for mod in inp.values():
        if isinstance(mod, Conjunciton):
            mod.state = {mod.name: 0 for mod in mod.connected_senders}

    return inp


def is_all_flipflops_off(modules: InputType) -> bool:
    for module in modules.values():
        if isinstance(module, FlipFlop) and module.state == 1:
            return False
    return True


def hit_button(broadcaster: Broadcaster) -> tuple[int, int]:
    pulse_queue: list[Module] = [broadcaster]
    n_high = 0
    n_low = 1

    # single button press
    while len(pulse_queue) != 0:
        module = pulse_queue.pop(0)
        next_modules, pulses = module.send()
        pulse_queue.extend(next_modules)
        high = pulses.count(1)
        n_high += high
        n_low += len(pulses) - high

    return n_high, n_low


def hit_button_n_times(n: int, modules: InputType) -> tuple[int, int, int]:
    broadcaster = next(
        module for module in modules.values() if isinstance(module, Broadcaster)
    )

    n_high = 0
    n_low = 0
    while n > 0:
        n_high_, n_low_ = hit_button(broadcaster)
        n_high += n_high_
        n_low += n_low_
        n -= 1
        if is_all_flipflops_off(modules):
            break
    return n, n_high, n_low


def part1(inp: str):
    modules_ = read_input(inp)
    modules = deepcopy(modules_)
    n, n_high, n_low = hit_button_n_times(1000, modules)
    ic(n, n_high, n_low)
    if n != 0:
        scale = 1000 // (1000 - n)
        n_high *= scale
        n_low *= scale

        n, new_n_high, new_n_low = hit_button_n_times(1000 % (1000 - n), modules)
        n_high += new_n_high
        n_low += new_n_low
    ic(n_high, n_low)

    return n_high * n_low


def naive_pt2(modules: InputType):
    broadcaster = next(
        module for module in modules.values() if isinstance(module, Broadcaster)
    )
    rx = next(module for module in modules.values() if isinstance(module, Output))

    n = 1
    pulse_queue: list[Module] = []
    while rx.last_signal != 0:
        pulse_queue: list[Module] = [broadcaster]
        # single button press
        while len(pulse_queue) != 0 and rx.last_signal != 0:
            module = pulse_queue.pop(0)
            next_modules, _ = module.send()
            pulse_queue.extend(next_modules)
        n += 1

    print(f"Part-2: {n}")


def part2(inp: str):
    pass
