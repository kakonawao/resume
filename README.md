# resume

Render a structured YAML resume into LaTeX or Markdown.

## Install

Requires Python >= 3.14 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Or install the package directly:

```bash
uv pip install -e .
```

## Usage

```bash
# LaTeX output (default)
uv run python main.py source.yaml

# Markdown output
uv run python main.py -f markdown source.yaml

# All formats
uv run python main.py -f all source.yaml

# Custom output path
uv run python main.py source.yaml -o output.tex
```

When installed, the `resume` CLI command is also available:

```bash
resume source.yaml
```

## YAML structure

The input YAML supports these top-level keys: `document`, `personal`, `summary`, `skills`, `languages`, `experience`, `education`, `my_day`, `links`. See `examples/example.yaml`.
