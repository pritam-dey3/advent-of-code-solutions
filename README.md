## Daily commands

Run `uv sync`, then activate the virtual environment to use `poe` directly.

Run these from the project root. The year defaults to the current year.

```bash
# Create day 1 files without downloading
poe setup 1

# Create files and download input + example (short alias: -dw)
poe setup 1 --also-download
poe setup 1 -dw

# Also create solution.rs
poe setup 1 --rust

# Run day 1, parts 1 and 2 with your puzzle input
poe run 1 1
poe run 1 2

# Run with the example instead (short alias: -t)
poe run 1 1 --is-test
poe run 1 1 -t

# Use named day/part options and a specific year
poe run -d 1 -p 2 --year 2025

# Run and submit
# Uses your puzzle input; do not combine with --is-test
poe run 1 1 --do-submit
poe run 1 1 -s

# Run the Rust solution;
poe run 1 1 --rust

# Run both the Python and Rust solutions and check they agree
poe run 1 1 --match
poe run 1 1 -m
```

## No AI
The aim of this project is that  **I solve the puzzles myself**, without using **any** AI assistance. I disable any and all AI assistance in my IDE when writing the solutions. When I get stuck, I conduct internet research in old school way.  AI does not solve, hint at, or debug the puzzle for me.

I had to use AI assitance for
* Copying my past year solutions (2017, 2020, 2021, 2023), including the Rust ones, to this repo and make them fit the current structure.
* Plumbing rust into `main.py`.
* Some CLI enhancements.