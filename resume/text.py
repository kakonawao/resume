from __future__ import annotations

from typing import Any, Callable

from resume.utils import (
    education_institution,
    format_date_range_md,
    format_phone,
    non_empty_skill_groups,
    normalize_text,
    present_renderers,
    skill_name,
    strip_trailing_blank_lines,
    title_from_key,
)


def render_markdown(data: dict[str, Any]) -> str:
    personal = data.get("personal") or {}
    lines = [
        f"# {personal.get('name', '')}",
        f"## {personal.get('title', '')}",
        "",
    ]

    contact = _render_md_contact(personal)
    if contact:
        lines.extend([contact, ""])

    for section_renderer in _MD_SECTION_RENDERERS:
        lines.extend(section_renderer(data))

    return strip_trailing_blank_lines(lines) + "\n"


def _render_md_contact(personal: dict[str, Any]) -> str:
    items = [
        str(renderer(value))
        for renderer, value in present_renderers(personal, _CONTACT_MD_RENDERERS)
    ]
    for label, url in (personal.get("links") or {}).items():
        items.append(f"[{title_from_key(str(label))}]({url})")
    return " | ".join(f"*{item}*" for item in items)


def _render_md_summary_section(data: dict[str, Any]) -> list[str]:
    summary = data.get("summary")
    if not summary:
        return []
    return ["## Summary", "", normalize_text(summary), ""]


def _render_md_skills_section(data: dict[str, Any]) -> list[str]:
    groups = list(non_empty_skill_groups(data.get("skills") or {}))
    if not groups:
        return []
    lines = ["## Skills", ""]
    for group, values in groups:
        names = ", ".join(skill_name(s) for s in values)
        lines.append(f"**{title_from_key(str(group))}:** {names}")
    lines.append("")
    return lines


def _render_md_languages_section(data: dict[str, Any]) -> list[str]:
    languages = data.get("languages") or []
    if not languages:
        return []
    lines = ["## Languages", ""]
    for language in languages:
        lines.append(f"- {language['language']}: {language['level']}")
    lines.append("")
    return lines


def _render_md_experience_section(data: dict[str, Any]) -> list[str]:
    experience = data.get("experience") or []
    if not experience:
        return []
    lines = ["## Experience", ""]
    for entry in reversed(experience):
        lines.extend(_render_md_experience_entries(entry))
        lines.append("")
    return lines


def _render_md_technologies(tech_list: list[str]) -> str:
    if not tech_list:
        return ""
    return f"**Technologies:** {', '.join(str(t) for t in tech_list)}"


def _render_md_experience_entries(entry: dict[str, Any]) -> list[str]:
    projects = entry.get("projects")
    lines = []

    if not projects:
        date_range = format_date_range_md(entry.get("start"), entry.get("end"))
        employer = str(entry.get("employer") or "")
        title = str(entry.get("role") or "")
        heading = f"### {title}" if title else f"### {employer}"
        lines.append(heading)
        if employer and title:
            lines.append(f"*{employer}*")
        lines.append(date_range)
        desc = " ".join(normalize_text(item) for item in (entry.get("description") or []))
        if desc:
            lines.append("")
            lines.append(desc)
        tech_line = _render_md_technologies(entry.get("technologies") or [])
        if tech_line:
            lines.append("")
            lines.append(tech_line)
        return lines

    employer_start = entry.get("start")
    employer_end = entry.get("end")
    entry_role = entry.get("role")

    prev_end = employer_start
    dated = []
    for p in projects:
        start = p.get("start") or prev_end or employer_start
        end = p.get("end")
        dated.append((p, start, end))
        if end:
            prev_end = end

    next_start = employer_end
    for i in range(len(dated) - 1, -1, -1):
        p, start, end = dated[i]
        if not end:
            end = next_start or employer_end
        dated[i] = (p, start, end)
        next_start = start

    for idx, (p, start, end) in enumerate(reversed(dated)):
        role = p.get("role") or entry_role or ""
        title = str(role)
        employer_label = str(entry.get("employer") or "")
        project_name = p.get("project")
        if project_name:
            employer_label = f"{employer_label} — {project_name}"
        date_range = format_date_range_md(start, end)

        heading = f"### {title}" if title else f"### {employer_label}"
        lines.append(heading)
        lines.append(f"*{employer_label}*")
        lines.append(date_range)
        desc = " ".join(normalize_text(item) for item in (p.get("description") or []))
        if desc:
            lines.append("")
            lines.append(desc)
        tech_line = _render_md_technologies(p.get("technologies") or [])
        if tech_line:
            lines.append("")
            lines.append(tech_line)

        if idx < len(dated) - 1:
            lines.append("")

    return lines


def _render_md_education_section(data: dict[str, Any]) -> list[str]:
    education = data.get("education") or []
    if not education:
        return []
    lines = ["## Education", ""]
    for entry in reversed(education):
        heading = f"### {entry.get('degree', '')} - {education_institution(entry)}"
        lines.append(heading)
        lines.append(format_date_range_md(entry.get("start"), entry.get("end")))
        desc = " ".join(normalize_text(item) for item in (entry.get("description") or []))
        if desc:
            lines.append("")
            lines.append(desc)
        lines.append("")
    return lines


_MD_SECTION_RENDERERS: tuple[Callable[[dict[str, Any]], list[str]], ...] = (
    _render_md_summary_section,
    _render_md_skills_section,
    _render_md_languages_section,
    _render_md_experience_section,
    _render_md_education_section,
)

_CONTACT_MD_RENDERERS: dict[str, Callable[[Any], str]] = {
    "location": str,
    "phone": format_phone,
    "email": str,
}
