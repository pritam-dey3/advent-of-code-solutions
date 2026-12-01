from pathlib import Path

from aocd.models import Puzzle


def setup_day(day: int, year: int):
    """Setup folder structure for specific year and day

    Args:
        day (int): Day
        year (int): Year
    """
    folder = Path(str(year)) / str(day)
    folder.mkdir(parents=True, exist_ok=True)
    solution = folder / "solution.py"
    if not solution.exists():
        solution.write_text(
            "def part1(inp: str):\n    pass\n\n\ndef part2(inp: str):\n    pass\n",
            encoding="utf-8",
        )
    for name in ("input.txt", "test.txt"):
        (folder / name).touch(exist_ok=True)


def download_example_and_input(day: int, year: int):
    """Download input and the first example, replacing input.txt and test.txt.

    Uses the aocd session configuration (for example, AOC_SESSION).

    Args:
        day (int): Day
        year (int): Year
    """
    puzzle = Puzzle(year=year, day=day)
    examples = puzzle.examples
    if not examples:
        raise ValueError(f"No example found for {year} day {day}")
    data = puzzle.input_data
    setup_day(day, year)
    folder = Path(str(year)) / str(day)
    (folder / "input.txt").write_text(data, encoding="utf-8")
    (folder / "test.txt").write_text(examples[0].input_data, encoding="utf-8")
