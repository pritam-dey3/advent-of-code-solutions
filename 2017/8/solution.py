import re
from collections import defaultdict


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    class Compiler:
        def __init__(self):
            self.variables = defaultdict(int)
            self.pat = re.compile(
                r"(\w+)\s(inc|dec)\s(-?\d+)\sif\s(\w+)\s([><=!]+)\s(-?\d+)"
            )

        def parse_inp(self, line: str) -> dict:
            m = self.pat.match(line)
            return {
                "var": m.group(1),
                "op": m.group(2),
                "val": m.group(3),
                "cond_var": m.group(4),
                "cond": m.group(5),
                "cond_val": m.group(6),
            }

        def condition(self, inp):
            var = self.variables[inp["cond_var"]]
            statement = str(var) + inp["cond"] + inp["cond_val"]
            return eval(statement)

        def apply(self, inp):
            if inp["op"] == "inc":
                self.variables[inp["var"]] += int(inp["val"])
            else:
                self.variables[inp["var"]] -= int(inp["val"])

        def compile(self, line):
            inp = self.parse_inp(line)
            if self.condition(inp):
                self.apply(inp)

    c = Compiler()
    for line in inp_lines:
        c.compile(line)

    return max(c.variables.values())


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    class Compiler:
        def __init__(self):
            self.variables = defaultdict(int)
            self.pat = re.compile(
                r"(\w+)\s(inc|dec)\s(-?\d+)\sif\s(\w+)\s([><=!]+)\s(-?\d+)"
            )
            self.max_val = -1

        def parse_inp(self, line: str) -> dict:
            m = self.pat.match(line)
            return {
                "var": m.group(1),
                "op": m.group(2),
                "val": m.group(3),
                "cond_var": m.group(4),
                "cond": m.group(5),
                "cond_val": m.group(6),
            }

        def condition(self, inp):
            var = self.variables[inp["cond_var"]]
            statement = str(var) + inp["cond"] + inp["cond_val"]
            return eval(statement)

        def apply(self, inp):
            var = self.variables[inp["var"]]
            if inp["op"] == "inc":
                var += int(inp["val"])
            else:
                var -= int(inp["val"])

            self.max_val = max(self.max_val, var)

            self.variables[inp["var"]] = var

        def compile(self, line):
            inp = self.parse_inp(line)
            if self.condition(inp):
                self.apply(inp)

    c = Compiler()
    for line in inp_lines:
        c.compile(line)

    return c.max_val
