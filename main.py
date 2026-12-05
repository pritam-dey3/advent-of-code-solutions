import time
from datetime import date
from typing import Annotated, Any, Literal

from aocd import submit
from cyclopts import App, Parameter

from utils import download_example_and_input, load_module, setup_day

CURRENT_YEAR = date.today().year
app = App()


def run_part(module: Any, part: Literal[1, 2], inp: str) -> tuple[Any, float]:
    start = time.time()
    ans = module.part1(inp) if part == 1 else module.part2(inp)
    return ans, time.time() - start


@app.default
def default(
    day: Annotated[int, Parameter(alias="-d")],
    part: Annotated[Literal[1, 2], Parameter(alias="-p")],
    year: int = CURRENT_YEAR,
    is_test: Annotated[bool, Parameter(alias=["-t", "--test"])] = False,
    do_submit: Annotated[bool, Parameter(alias=["-s"])] = False,
    rust: Annotated[bool, Parameter(alias=["--rust"])] = False,
    match: Annotated[bool, Parameter(alias=["-m", "--match"])] = False,
):
    langs = ["python", "rust"] if match else ["rust" if rust else "python"]

    with open(f"{year}/{day}/{'test' if is_test else 'input'}.txt", "r") as f:
        inp = f.read()

    results: dict[str, Any] = {}
    for lang in langs:
        module = load_module(day, year, rust=lang == "rust")
        ans, elapsed = run_part(module, part, inp)
        print(
            f"Day-{day} Part-{part} {lang} finished in {elapsed} seconds.\nAnswer = {ans}"
        )
        results[lang] = ans

    ans = results[langs[0]]
    if match:
        if results["python"] != results["rust"]:
            raise SystemExit(
                f"Results do not match: python = {results['python']}, "
                f"rust = {results['rust']}"
            )
        print("Python and rust results match.")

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
    rust: Annotated[bool, Parameter(alias=["--rust"])] = False,
):
    setup_day(day, year, rust=rust)
    if also_download:
        download_example_and_input(day, year)


if __name__ == "__main__":
    app()
