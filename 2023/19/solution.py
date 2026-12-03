from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Part:
    x: int
    m: int
    a: int
    s: int


class Workflow:
    def __init__(self, name: str, rules: str):
        self.name = name
        self.rules: list[tuple[str, str, int, str]] = []
        for rule in rules.split(",")[:-1]:
            m = re.match(r"([x|m|a|s])([<|>])(\d+):(\w+)", rule)
            if not m:
                raise ValueError(f"Invalid rule {rule}")
            self.rules.append((m.group(1), m.group(2), int(m.group(3)), m.group(4)))
        self.rules.append(("", "", 0, rules.split(",")[-1]))

    def apply(self, part: Part) -> str:
        for attr, op, val, target in self.rules[:-1]:
            if op == "<":
                if getattr(part, attr) < (val):
                    return target
            elif op == ">" and getattr(part, attr) > (val):
                return target
        return self.rules[-1][3]

    def __repr__(self):
        return f"{self.name}: {self.rules}"


InputType = tuple[dict[str, Workflow], list[Part]]


def load_parts(str_parts: list[str]) -> list[Part]:
    parts: list[Part] = []

    for str_part in str_parts:
        x = re.search(r"x=(\d+)", str_part)
        m = re.search(r"m=(\d+)", str_part)
        a = re.search(r"a=(\d+)", str_part)
        s = re.search(r"s=(\d+)", str_part)
        if x and m and a and s:
            parts.append(
                Part(int(x.group(1)), int(m.group(1)), int(a.group(1)), int(s.group(1)))
            )
        else:
            raise ValueError(f"Invalid part {str_part}")
    return parts


def load_workflows(str_workflows: list[str]) -> dict[str, Workflow]:
    workflows: dict[str, Workflow] = {}

    for str_workflow in str_workflows:
        name = re.search(r"(\w+)\{", str_workflow)
        rule = re.search(r"{([\w<>:,]+)}", str_workflow)
        if name and rule:
            workflows[name.group(1)] = Workflow(name.group(1), rule.group(1))
        else:
            raise ValueError(f"Invalid workflow {str_workflow}")
    return workflows


def read_input(inp: str) -> InputType:
    lines = inp.splitlines(keepends=True)

    dividor = lines.index("\n")
    workflows = load_workflows(lines[:dividor])
    parts = load_parts(lines[dividor + 1 :])
    return workflows, parts


def part1(inp: str):
    inp = read_input(inp)
    workflows, parts = inp
    accepted_parts: list[Part] = []

    for part in parts:
        current_workflow = "in"
        # ic(part)
        while current_workflow not in ("A", "R"):
            current_workflow = workflows[current_workflow].apply(part)
            # ic(current_workflow)
        if current_workflow == "A":
            accepted_parts.append(part)

    res = 0
    for part in accepted_parts:
        res += part.x + part.m + part.a + part.s

    return res


class Category:
    def __init__(self, min_: int | None = None, max_: int | None = None) -> None:
        self.min = 0 if not min_ else min_
        self.max = 4001 if not max_ else max_

    def update(self, op: str, val: int) -> None:
        if op == ">":
            self.min = max(self.min, val)
        elif op == "<":
            self.max = min(self.max, val)


class SuperPart:
    def __init__(self) -> None:
        self.x = Category()
        self.m = Category()
        self.a = Category()
        self.s = Category()

    @property
    def dist_combs(self) -> int:
        comb = 1
        comb *= self.x.max - self.x.min - 1
        comb *= self.m.max - self.m.min - 1
        comb *= self.a.max - self.a.min - 1
        comb *= self.s.max - self.s.min - 1
        return comb

    def update(self, attr: str, op: str, val: int) -> None:
        target_dim = getattr(self, attr)
        target_dim.update(op, val)

    def clone(self):
        sp = SuperPart()
        sp.x = Category(self.x.min, self.x.max)
        sp.m = Category(self.m.min, self.m.max)
        sp.a = Category(self.a.min, self.a.max)
        sp.s = Category(self.s.min, self.s.max)
        return sp

    def __repr__(self) -> str:
        return (
            f"x={self.x.min} - {self.x.max}, m={self.m.min} - {self.m.max},\n"
            f" a={self.a.min} - {self.a.max}, s={self.s.min} - {self.s.max}\n"
        )


def workflow_super_apply(
    workflow: Workflow, part: SuperPart
) -> list[tuple[SuperPart, str]]:
    rules = workflow.rules
    super_parts: list[SuperPart] = [part.clone() for _ in range(len(rules))]
    super_parts_n_targets: list[tuple[SuperPart, str]] = []

    for i, part_ in enumerate(super_parts):
        target = ""
        for j, rule in enumerate(rules[: i + 1]):
            attr, op, val, target = rule
            if i != j:
                op = ">" if op == "<" else "<"
                val += 1 if op != ">" else -1
            if attr:
                part_.update(attr, op, val)
        super_parts_n_targets.append((part_, target))

    return super_parts_n_targets


def get_combinations(
    workflows: dict[str, Workflow], part: SuperPart, current_workflow: str
) -> list[SuperPart]:
    combinations = workflow_super_apply(workflows[current_workflow], part)
    accepted_parts: list[SuperPart] = []

    for part_, target in combinations:
        if target == "A":
            accepted_parts.append(part_)
        elif target == "R":
            del part_
            continue
        else:
            accepted_parts.extend(get_combinations(workflows, part_, target))
    return accepted_parts


def part2(inp: str):
    inp = read_input(inp)
    workflows, _ = inp
    sp = SuperPart()
    accepted_parts = get_combinations(workflows, sp, "in")

    res = 0
    for part in accepted_parts:
        res += part.dist_combs

    return res
