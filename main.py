import importlib.util
import sys
import time
from datetime import date
from typing import Annotated, Literal

from aocd import submit
from cyclopts import App, Parameter

from utils import download_example_and_input, setup_day

CURRENT_YEAR = date.today().year
app = App()


@app.default
def default(
    day: Annotated[int, Parameter(alias="-d")],
    part: Annotated[Literal[1, 2], Parameter(alias="-p")],
    year: int = CURRENT_YEAR,
    is_test: Annotated[bool, Parameter(alias=["-t", "--test"])] = False,
    do_submit: Annotated[bool, Parameter(alias=["-s"])] = False,
):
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

    with open(f"{year}/{day}/{'test' if is_test else 'input'}.txt", "r") as f:
        inp = f.read()

    start = time.time()
    if part == 1:
        ans = module.part1(inp)
    else:
        ans = module.part2(inp)

    elapsed = time.time() - start

    print(
        f"Day-{day} Part-{part} script finished in {elapsed} seconds.\nAnswer = {ans}"
    )

    if do_submit:
        assert not is_test, "Test results should not be submitted"
        submit(ans, part="a" if part == 1 else "b", day=day, year=year)


@app.command
def download(
    day: Annotated[int, Parameter(alias="-d")],
    year: Annotated[int, Parameter(alias="-y")] = CURRENT_YEAR,
):
    download_example_and_input(day, year)


@app.command
def setup(
    day: Annotated[int, Parameter(alias="-d")],
    year: Annotated[int, Parameter(alias="-y")] = CURRENT_YEAR,
    also_download: Annotated[bool, Parameter(alias=["-dw", "--download"])] = False,
):
    setup_day(day, year)
    if also_download:
        download_example_and_input(day, year)


if __name__ == "__main__":
    app()
