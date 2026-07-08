from __future__ import annotations

import datetime as dt
from typing import Any, Callable


WHEEL_COLORS = [
    "maincolor!40",
    "maincolor!25",
    "maincolor!30",
    "maincolor!15",
    "maincolor!35",
    "maincolor!20",
]


def format_date_range(start: Any, end: Any) -> str:
    return f"{_format_year(start)} -- {_format_year(end)}"


def format_date_range_md(start: Any, end: Any) -> str:
    return f"{_format_date_md(start)} -- {_format_date_md(end)}"


def _format_date_md(value: Any) -> str:
    if value is None:
        return "Present"
    text = str(value)
    parts = text.split("-")
    try:
        if len(parts) == 3:
            return dt.date(int(parts[0]), int(parts[1]), int(parts[2])).strftime("%b %Y")
        if len(parts) == 2:
            return dt.date(int(parts[0]), int(parts[1]), 1).strftime("%b %Y")
    except (ValueError, IndexError):
        pass
    if len(parts) >= 1 and text[:4].isdigit():
        return text[:4]
    return text


def _format_year(value: Any) -> str:
    if value is None:
        return "now"
    if isinstance(value, dt.date):
        return str(value.year)
    text = str(value)
    if len(text) >= 4 and text[:4].isdigit():
        return text[:4]
    return latex_escape(text)


def format_name(name: Any) -> str:
    parts = str(name).split()
    if len(parts) >= 2:
        return latex_escape(parts[0]) + r"\\" + latex_escape(" ".join(parts[1:]))
    return latex_escape(name)


def format_phone(phone: Any) -> str:
    if isinstance(phone, int) and phone > 0:
        return f"+{phone}"
    return str(phone)


def language_level(value: Any) -> int:
    return clamp(int(value), 1, 5)


def clamp(value: int, lower: int, upper: int) -> int:
    return max(lower, min(value, upper))


def title_from_key(key: str) -> str:
    return key.replace("_", " ").title()


def skill_name(skill: Any) -> str:
    if isinstance(skill, dict):
        return str(skill.get("skill") or skill.get("name") or "")
    return str(skill)


def normalize_text(value: Any) -> str:
    return " ".join(str(value).split())


def strip_trailing_blank_lines(lines: list[str]) -> str:
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def present_renderers(
    source: dict[str, Any],
    renderers: dict[str, Callable[[Any], str]],
) -> list[tuple[Callable[[Any], str], Any]]:
    return [
        (renderer, source[key])
        for key, renderer in filter(lambda item: bool(source.get(item[0])), renderers.items())
    ]


def non_empty_skill_groups(skills: dict[str, list[Any]]) -> list[tuple[str, list[Any]]]:
    return [
        (str(group), values)
        for group, values in filter(lambda item: bool(item[1]), skills.items())
    ]


def indent(text: str, tabs: int) -> str:
    prefix = "\t" * tabs
    return "\n".join(prefix + line if line else line for line in text.splitlines())


def latex_escape(value: Any) -> str:
    text = str(value)
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(character, character) for character in text)


def _render_doc_options(options: list[str]) -> list[str]:
    return [f"\t{opt}," for opt in options]


def education_institution(entry: dict[str, Any]) -> str:
    institution = str(entry.get("institution") or "")
    if location := entry.get("location"):
        return f"{institution}, {location}"
    return institution
