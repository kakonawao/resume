# AGENTS.md - resume

## Project overview

Python CLI tool (`main.py`) that renders a YAML resume (`source.yaml`) into LaTeX (default) or Markdown. Output uses the [FortySecondsCV](https://github.com/PandaScience/FortySecondsCV) LaTeX class.

## Package management

Managed with **uv** (not pip). Lockfile is `uv.lock`, config is `pyproject.toml`.

- Sync venv: `uv sync`
- Add dep: `uv add <package>`
- Run: `uv run python main.py`

## Commands

- Render LaTeX: `uv run python main.py input.yaml`  → writes `input.tex`
- Render Markdown: `uv run python main.py -f markdown input.yaml`  → writes `input.md`
- Render all formats: `uv run python main.py -f all input.yaml`  → writes `input.tex`, `input.md`
- Custom output path: `uv run python main.py input.yaml -o output.tex`

## Dependencies

- `PyYAML>=6.0` (only dependency)
- Requires **Python >= 3.14**

## Output formats

- `latex` or `tex` (default) — LaTeX document (`.tex`)
- `markdown` or `md` — Markdown (`.md`)
- `all` — write all supported formats

## LaTeX classes

The LaTeX class is selected via `document.class` in YAML:

- **`fortysecondscv`** — FortySecondsCV class with front/back sidebar layout. Uses `\cvitem{}` and splits experience across two pages (front sidebar page 1, back sidebar + remaining + education on page 2).

## Data source

`source.yaml` — structured YAML with keys: `personal`, `summary`, `skills`, `languages`, `experience`, `education`, `my_day`, `links`.

## Test / CI

No test framework, no CI, no linter, no formatter configured.