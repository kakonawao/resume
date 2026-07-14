# AGENTS.md - resume

## Project overview

Python CLI tool that renders a structured YAML resume into LaTeX or Markdown. Output targets the [FortySecondsCV](https://github.com/PandaScience/FortySecondsCV) LaTeX class.

## Requirements

- Python >= 3.14 (enforced in `pyproject.toml`)
- [uv](https://docs.astral.sh/uv/) for package management

## Quick start

```bash
uv sync
```

## Commands

### Rendering

```bash
# LaTeX (default) → input.tex
uv run python main.py input.yaml

# Markdown → input.md
uv run python main.py -f markdown input.yaml

# All formats → input.tex + input.md
uv run python main.py -f all input.yaml

# Custom output path
uv run python main.py input.yaml -o output.tex
```

When installed (`uv pip install -e .`), the `resume` CLI entrypoint is also available.

### Tests

```bash
# Run all tests
uv run pytest

# Run a single test file
uv run pytest tests/test_cli.py

# Run a single test class or method
uv run pytest tests/test_cli.py::TestNormalizeFormat::test_normalization
```

Tests use pytest (dev dependency). Test fixtures load `tests/sample.yaml` via `tests/conftest.py`.

## Architecture

- `resume/cli.py` — entrypoint, argument parsing, format dispatch, file I/O
- `resume/latex/fortysecondscv.py` — LaTeX renderer for the FortySecondsCV class
- `resume/text.py` — Markdown renderer
- `resume/utils.py` — shared formatting, escaping, and helper functions
- `examples/example.yaml` — reference YAML schema
- `tests/sample.yaml` — test fixture data

## Data format

YAML input supports these top-level keys: `document`, `personal`, `summary`, `skills`, `languages`, `experience`, `education`, `my_day`, `links`. See `examples/example.yaml`.

The `document.class` key selects the LaTeX class (currently only `fortysecondscv`).

## Constraints

- Only dependency at runtime: `PyYAML>=6.0`
- No linter or formatter configured — follow existing code style
- No CI configured
