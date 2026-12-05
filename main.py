import time
from datetime import date
from types import ModuleType
from typing import Annotated, Literal

from aocd import submit
from cyclopts import App, Parameter

from utils import download_example_and_input, load_module, parse_test_cases, setup_day

CURRENT_YEAR = date.today().year
app = App()


def run_part(module: ModuleType, part: Literal[1, 2], inp: str):
    start = time.time()
    ans = module.part1(inp) if part == 1 else module.part2(inp)
    return ans, time.time() - start


def run_test_cases(
    text: str, day: int, year: int, part: Literal[1, 2], langs: list[str], match: bool
) -> None:
    try:
        cases = parse_test_cases(text)
    except ValueError as e:
        raise SystemExit(str(e)) from e

    rust = None
    failed = skipped = 0

    for case in cases:
        if case.skip:
            skipped += 1
            print(f"Day-{day} Part-{part} [{case.name}]: SKIP")
            continue

        answers: dict[str, object] = {}
        case_failed = False
        for lang in langs:
            if lang == "rust":
                rust = rust or load_module(day, year, rust=True)
                module = rust
            else:
                # Reload so module-level state cannot leak between cases.
                module = load_module(day, year)

            ans, elapsed = run_part(module, part, case.input)
            answers[lang] = ans
            prefix = f"Day-{day} Part-{part} [{case.name}] {lang}"
            if case.expected is None:
                print(f"{prefix}: {ans} ({elapsed:.4f}s)")
            elif str(ans).strip() == case.expected:
                print(f"{prefix}: PASS ({ans})")
            else:
                print(f"{prefix}: FAIL (expected {case.expected}, got {ans})")
                case_failed = True

        if match and answers["python"] != answers["rust"]:
            print(
                f"Day-{day} Part-{part} [{case.name}]: FAIL "
                f"(python = {answers['python']}, rust = {answers['rust']})"
            )
            case_failed = True

        failed += case_failed

    passed = len(cases) - skipped - failed
    print(
        f"\nDay-{day} Part-{part}: {passed} passed, {failed} failed, {skipped} skipped."
    )
    if failed:
        raise SystemExit(1)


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

    if is_test:
        assert not do_submit, "Test results should not be submitted"
        run_test_cases(inp, day, year, part, langs, match)
        return

    results: dict[str, object] = {}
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
