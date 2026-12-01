Setup new python project repository.

```bash
uvx copier copy gh:pritam-dey3/py-project-init . --trust
```

## Daily commands

Run `uv sync`, then activate the virtual environment to use `poe` directly
(`.\.venv\Scripts\Activate.ps1` in PowerShell). Alternatively, use `uv run poe`.

```powershell
poe run 1 1 --year 2025 --is-test
poe download 1 --year 2025
poe setup 1 --year 2025 --also-download
```

These forward to `uv run main.py`, `uv run main.py download`, and
`uv run main.py setup`, respectively. The year defaults to `CURRENT_YEAR` in
`main.py`; omit `--also-download` to create files without downloading data.
