import importlib
import importlib.util
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

from aocd.models import Puzzle

RUST_SOLUTION = """use pyo3::prelude::*;

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    todo!()
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    todo!()
}
"""

DAYS_BLOCK = re.compile(r"(days!\s*\{)(.*?)(\})", re.DOTALL)

TEST_HEADER = re.compile(r"^(@{9}.*)$", re.MULTILINE)
TEST_TAG = re.compile(r"\[([^\]]*)\]")


@dataclass
class TestCase:
    """A single input from test.txt."""

    name: str
    input: str
    expected: str | None = None
    skip: bool = False


def parse_test_cases(text: str) -> list[TestCase]:
    """Split test.txt into cases separated by `@@@@@@@@@ [n: name] [e: expected]`."""
    parts = TEST_HEADER.split(text)
    preamble = parts[0].strip("\n")
    cases = [TestCase("1", preamble)] if preamble else []

    for header, body in zip(parts[1::2], parts[2::2]):
        name = expected = None
        skip = False
        for tag in TEST_TAG.findall(header):
            key, _, value = tag.partition(":")
            key, value = key.strip().lower(), value.strip()
            if key == "n":
                name = value
            elif key == "e":
                expected = value
            elif key == "skip":
                skip = True
            else:
                raise ValueError(f"Unknown test case tag [{key}]")

        if expected is None:
            raise ValueError(f"Missing [e: expected] in header: {header.strip()!r}")

        name = name or str(len(cases) + 1)
        cases.append(TestCase(name, body.strip("\n"), expected, skip))

    return cases or [TestCase("1", "")]


def register_rust_day(day: int, year: int) -> str:
    """Register a day in aoc_rust_lib.rs so it is built into aoc_rust.

    Args:
        day (int): Day
        year (int): Year

    Returns:
        str: Rust module name for the day, for example y26d01
    """
    module_name = f"y{year % 100:02d}d{day:02d}"
    lib = Path(__file__).parent / "aoc_rust_lib.rs"
    text = lib.read_text(encoding="utf-8")
    if re.search(rf"\b{module_name}\s*=", text):
        return module_name

    match = DAYS_BLOCK.search(text)
    if match is None:
        raise ValueError("Could not find the days! block in aoc_rust_lib.rs")

    entry = f'    {module_name} = "{year}/{day}/solution.rs",\n'
    start = match.start(3)
    if not text[:start].endswith("\n"):
        entry = "\n" + entry
    lib.write_text(text[:start] + entry + text[start:], encoding="utf-8", newline="")
    return module_name


def build_rust_module():
    """Build the Rust extension module in place using maturin."""
    maturin = Path(sys.executable).with_name(
        "maturin.exe" if sys.platform == "win32" else "maturin"
    )
    if not maturin.exists():
        found = shutil.which("maturin")
        if found is None:
            raise SystemExit("maturin is not installed; run `uv sync`")
        maturin = Path(found)
    if subprocess.run(
        [maturin, "develop"], check=False, cwd=Path(__file__).parent
    ).returncode:
        raise SystemExit("`maturin develop` failed")


def load_module(day: int, year: int, rust: bool = False) -> ModuleType:
    """Load the solution module for a specific year and day

    Args:
        day (int): Day
        year (int): Year
        rust (bool): Load the Rust module instead of solution.py

    Returns:
        ModuleType: Module exposing part1 and part2
    """
    if rust:
        solution = Path(str(year)) / str(day) / "solution.rs"
        if not solution.exists():
            raise SystemExit(f"{solution} not found; run `poe setup {day} --rust`")
        module_name = register_rust_day(day, year)
        build_rust_module()
        try:
            module = importlib.import_module(f"aoc_rust.{module_name}")
        except ModuleNotFoundError as e:
            raise SystemExit(f"{module_name} is not available after building") from e
    else:
        sys.path.insert(0, f"{year}/{day}")
        spec = importlib.util.spec_from_file_location(
            "aoc_script", f"{year}/{day}/solution.py"
        )
        assert spec is not None and spec.loader is not None, (
            f"Day-{day} files can not be found"
        )
        module = importlib.util.module_from_spec(spec)
        sys.modules["aoc_script"] = module
        spec.loader.exec_module(module)

    assert hasattr(module, "part1") and hasattr(module, "part2"), (
        f"Day-{day} file functions are not configured properly"
    )
    return module


def setup_day(day: int, year: int, rust: bool = False):
    """Setup folder structure for specific year and day

    Args:
        day (int): Day
        year (int): Year
        rust (bool): Also create solution.rs
    """
    folder = Path(str(year)) / str(day)
    folder.mkdir(parents=True, exist_ok=True)
    solution = folder / "solution.py"
    if not solution.exists():
        solution.write_text(
            "def part1(inp: str):\n    pass\n\n\ndef part2(inp: str):\n    pass\n",
            encoding="utf-8",
        )
    solution_rs = folder / "solution.rs"
    if rust:
        if not solution_rs.exists():
            solution_rs.write_text(RUST_SOLUTION, encoding="utf-8")
        register_rust_day(day, year)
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
