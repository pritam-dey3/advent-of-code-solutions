## Daily commands

Run `uv sync`, then activate the virtual environment to use `poe` directly.

Run these from the project root. The year defaults to the current year.

```bash
# Create day 1 files without downloading
poe setup 1

# Create files and download input + example (short alias: -dw)
poe setup 1 --also-download
poe setup 1 -dw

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
```

## No AI
The aim of this project is to solve all the problems **without** using **any** AI assistance. All the code in this repo is written by hand. I disable any and all AI assistance in my IDE when writing code for this repo. When I get stuck, I conduct internet research in old school way.