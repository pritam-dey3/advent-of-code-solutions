## Daily commands

Run `uv sync`, then activate the virtual environment to use `poe` directly. Alternatively, use `uv run poe`.

```powershell
poe run 1 1 --year 2025 --is-test
poe download 1 --year 2025
poe setup 1 --year 2025 --also-download
```

These forward to `uv run main.py`, `uv run main.py download`, and
`uv run main.py setup`, respectively. The year defaults to `CURRENT_YEAR` in
`main.py`; omit `--also-download` to create files without downloading data.

## No AI
The aim of this project is to solve all the problems **without** using **any** AI assistance. All the code in this repo is written by hand. When I get stuck, I conduct internet research in old school way.