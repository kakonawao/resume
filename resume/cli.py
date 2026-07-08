from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Callable

import yaml

from resume.latex.fortysecondscv import render_fortysecondscv
from resume.text import render_markdown


_FORMAT_EXT: dict[str, str] = {
    "latex": "tex",
    "markdown": "md",
}


def normalize_format(fmt: str) -> str:
    return {"tex": "latex", "md": "markdown"}.get(fmt, fmt)


def main() -> int:
    args = parse_args()
    data = _load_source(args.source)
    fmt = normalize_format(args.format)

    if args.output is None:
        ext = _FORMAT_EXT.get(fmt, "tex")
        args.output = args.source.with_suffix(f".{ext}")

    if fmt == "all":
        for out_fmt, ext in _FORMAT_EXT.items():
            path = args.output.with_suffix(f".{ext}")
            path.write_text(render(data, out_fmt), encoding="utf-8")
        return 0

    rendered = render(data, fmt)
    args.output.write_text(rendered, encoding="utf-8")
    return 0


def parse_args(args: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render a resume YAML source file.",
    )
    parser.add_argument(
        "source",
        type=Path,
        help="YAML resume data source.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output path. Defaults to source file stem with format extension.",
    )
    parser.add_argument(
        "-f",
        "--format",
        choices=("latex", "tex", "markdown", "md", "all"),
        default="latex",
        help="Render format. Defaults to latex (.tex). Use 'all' to print all formats.",
    )
    return parser.parse_args(args)


def _load_source(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as source_file:
        data = yaml.safe_load(source_file)

    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a YAML mapping at the top level")

    return data


def render(data: dict[str, Any], output_format: str) -> str:
    try:
        renderer = _OUTPUT_RENDERERS[output_format]
    except KeyError:
        raise ValueError(f"Unsupported render format: {output_format}") from None
    return renderer(data)


def render_resume(data: dict[str, Any]) -> str:
    doc = data.get("document") or {}
    doc_class = doc.get("class", "fortysecondscv")
    renderer = _LATEX_CLASS_RENDERERS.get(doc_class)
    if renderer is None:
        raise ValueError(f"Unknown document class: {doc_class!r}")
    return renderer(data)


_OUTPUT_RENDERERS: dict[str, Callable[[dict[str, Any]], str]] = {
    "latex": render_resume,
    "markdown": render_markdown,
}

_LATEX_CLASS_RENDERERS: dict[str, Callable[[dict[str, Any]], str]] = {
    "fortysecondscv": render_fortysecondscv,
}
