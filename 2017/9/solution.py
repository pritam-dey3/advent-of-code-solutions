from io import StringIO


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    # sys.setrecursionlimit(1500)

    class Group:
        def __init__(self, score=0, content=StringIO("")) -> None:  # noqa: B008
            self.score: int = score
            self.children: list[Group] = []
            self.parse_content(content)

        def parse_content(self, content: StringIO) -> None:
            current_char = "."
            garbage = False
            while current_char:
                current_char = content.read(1)
                if current_char == "!":
                    current_char = content.read(1)
                    continue
                elif garbage and current_char == ">":
                    garbage = False
                    continue
                elif garbage and current_char != ">":
                    continue
                elif current_char == "<" and not garbage:
                    garbage = True
                    continue
                elif current_char == "{":
                    self.children.append(Group(self.score + 1, content))
                    continue
                elif current_char == "}" and not garbage:
                    return
                else:
                    pass
            return

        def get_score(self) -> int:
            score = self.score
            for child in self.children:
                score += child.get_score()
            # print(self.score)
            return score

    main_group = Group(content=StringIO(inp_lines[0].strip()))

    return main_group.get_score()


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    # sys.setrecursionlimit(1500)

    class Group:
        def __init__(self, score=0, content=StringIO("")) -> None:  # noqa: B008
            self.score: int = score
            self.garbage_count = 0
            self.children: list[Group] = []
            self.parse_content(content)

        def parse_content(self, content: StringIO) -> None:
            current_char = "."
            garbage = False
            while current_char:
                current_char = content.read(1)
                if current_char == "!":
                    current_char = content.read(1)
                    continue
                elif garbage and current_char == ">":
                    garbage = False
                    continue
                elif garbage and current_char != ">":
                    self.garbage_count += 1
                    continue
                elif current_char == "<" and not garbage:
                    garbage = True
                    continue
                elif current_char == "{":
                    self.children.append(Group(self.score + 1, content))
                    continue
                elif current_char == "}" and not garbage:
                    return
                else:
                    pass
            return

        def get_score(self) -> int:
            score = self.score
            for child in self.children:
                score += child.get_score()
            # print(self.score)
            return score

        def get_total_garbage(self) -> int:
            gc = self.garbage_count
            for child in self.children:
                gc += child.get_total_garbage()
            # print(self.score)
            return gc

    main_group = Group(content=StringIO(inp_lines[0].strip()))

    return main_group.get_total_garbage()
