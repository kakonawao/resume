from __future__ import annotations

from typing import Any, Callable

from resume.utils import (
    WHEEL_COLORS,
    _render_doc_options,
    clamp,
    format_date_range,
    format_name,
    format_phone,
    indent,
    language_level,
    latex_escape,
    non_empty_skill_groups,
    present_renderers,
    skill_name,
    title_from_key,
)


def render_fortysecondscv(data: dict[str, Any]) -> str:
    personal = data.get("personal") or {}
    doc = data.get("document") or {}
    doc_class = doc.get("class", "fortysecondscv")
    doc_options = doc.get("options", ["a4paper", "10pt"])
    doc_preamble = doc.get("preamble", "")
    lines = [
        "% Generated from YAML source. Manual changes may be overwritten.",
        r"\documentclass[",
        *(_render_doc_options(doc_options) if doc.get("options") else ["\ta4paper,", "\t10pt,"]),
        rf"]{{{doc_class}}}",
        "",
    ]
    if doc_preamble:
        lines.append(doc_preamble.strip())
        lines.append("")
    my_day = doc.get("my_day")
    experience = list(reversed(data.get("experience") or []))
    front_exp = experience[:3]
    back_exp = experience[3:]

    lines.extend([
        r"\usepackage{microtype}",
        r"\usepackage{ragged2e}",
        r"\ifxetexorluatex",
        "\t" + r"\usepackage{fontspec}",
        "\t" + r"\defaultfontfeatures{Ligatures=TeX}",
        r"\else",
        "\t" + r"\usepackage[utf8]{inputenc}",
        "\t" + r"\usepackage[T1]{fontenc}",
        r"\fi",
        r"\usepackage{amssymb}",
    ])

    if my_day:
        lines.extend([
            r"\usepackage{smartdiagram}",
            r"\smartdiagramset{",
            "\t" + r"bubble center node font = \footnotesize,",
            "\t" + r"bubble node font = \footnotesize,",
            "\t" + r"bubble center node size = 0.4\sidebartextwidth,",
            "\t" + r"bubble node size = 0.25\sidebartextwidth,",
            "\t" + r"distance center/other bubbles = 1.5em,",
            "\t" + r"bubble center node color = maincolor!70,",
            "\t" + r"set color list = {maincolor!10, maincolor!40,",
            "\t" + r"maincolor!20, maincolor!60, maincolor!35},",
            "\t" + r"bubble fill opacity = 0.8,",
            r"}",
        ])

    lines.append("")
    lines.append(_render_personal(personal))
    lines.append(_render_front_sidebar(data, doc.get("skill_icons", {})))
    lines.append(_render_back_sidebar(data))
    lines.append(r"\begin{document}")
    lines.append("")
    lines.append(r"\makefrontsidebar")
    lines.append("")

    if experience:
        lines.append(r"\cvsection{Working Experience}")
        lines.append(r"\begin{cvtable}[3]")
        lines.append(_render_experience_slice(front_exp))
        lines.append(r"\end{cvtable}")
        lines.append("")
        lines.append(r"\newpage")
        lines.append(r"\makebacksidebar")
        lines.append("")
        if back_exp:
            lines.append(r"\begin{cvtable}[3]")
            lines.append(_render_experience_slice(back_exp))
            lines.append(r"\end{cvtable}")
    else:
        lines.append(r"\newpage")
        lines.append(r"\makebacksidebar")
        lines.append("")

    lines.append(_render_latex_education_section(data))
    lines.append("")
    lines.extend([
        r"\newgeometry{",
        "\t" + r"top=\topbottommargin,",
        "\t" + r"bottom=\topbottommargin,",
        "\t" + r"right=\leftrightmargin,",
        "\t" + r"left=\leftrightmargin",
        r"}",
        "",
        r"\end{document}",
        "",
    ])
    return "\n".join(line for line in lines if line is not None)


def _render_personal(personal: dict[str, Any]) -> str:
    lines = [
        renderer(value)
        for renderer, value in present_renderers(personal, _PERSONAL_LATEX_RENDERERS)
    ]
    return "\n".join(lines)


def _render_personal_name(name: Any) -> str:
    return rf"\cvname{{{format_name(name)}}}"


def _render_personal_title(title: Any) -> str:
    return rf"\cvjobtitle{{{latex_escape(title)}}}"


def _render_personal_location(location: Any) -> str:
    return rf"\cvcustomdata{{\faHome}}{{{latex_escape(location)}}}"


def _render_personal_phone(phone: Any) -> str:
    return rf"\cvphone{{{latex_escape(format_phone(phone))}}}"


def _render_personal_email(email: Any) -> str:
    return rf"\cvmail{{{latex_escape(email)}}}"


def _render_front_sidebar(data: dict[str, Any], skill_icons: dict[str, str]) -> str:
    groups = list(non_empty_skill_groups(data.get("skills") or {}))
    summary = data.get("summary")

    if not groups and not summary:
        return "\\addtofrontsidebar{}"

    lines = [
        r"\addtofrontsidebar{",
    ]

    if summary:
        lines.append("")
        lines.append("\t" + r"\profilesection{About Me}")
        lines.append("\t" + rf"\aboutme{{{latex_escape(str(summary).strip())}}}")

    if groups:
        lines.append("")
        lines.append("\t" + r"\profilesection{Skills}")
        for group, values in groups:
            lines.extend(_render_latex_skill_group(group, values, skill_icons))

    lines.extend(["", r"}", ""])
    return "\n".join(lines)


def _render_latex_skill_group(group: str, values: list[Any], skill_icons: dict[str, str]) -> list[str]:
    label = latex_escape(title_from_key(str(group)))
    lines = ["\t" + rf"\textbf{{{label}}}\par"]
    for skill in values:
        name = latex_escape(skill_name(skill))
        icon = _skill_icon(skill_name(skill), skill_icons)
        level = clamp(int(skill["level"]), 1, 5) if isinstance(skill, dict) and skill.get("level") else 0
        if level:
            lines.append("\t" + rf"\pointskill{{{icon}}}{{{name}}}{{{level}}}")
        else:
            lines.append("\t" + name)
    return lines


def _skill_icon(name: str, skill_icons: dict[str, str]) -> str:
    icon = skill_icons.get(name, "check")
    return rf"\faIcon{{{icon}}}"


def _render_back_sidebar(data: dict[str, Any]) -> str:
    lines = [
        r"\addtobacksidebar{",
        "\t" + r"\graphicspath{{pics/flags/}}",
        "",
    ]

    for section_renderer in _BACK_SIDEBAR_RENDERERS:
        lines.extend(section_renderer(data))

    lines.extend([r"}", ""])
    return "\n".join(lines)



def _render_latex_my_day_sidebar(data: dict[str, Any]) -> list[str]:
    my_day = (data.get("document") or {}).get("my_day")
    if not my_day:
        return []

    return [
        "\t" + r"\profilesection{My Day}",
        "",
        _render_wheelchart(my_day),
        "",
    ]


def _render_latex_languages_sidebar(data: dict[str, Any]) -> list[str]:
    languages = data.get("languages") or []
    lines = ["\t" + r"\profilesection{Languages}"]
    lines.extend("\t" + _render_language(language) for language in languages)
    lines.append("")
    return lines if languages else []


def _wheel_label_width(label: str) -> str:
    raw = len(label) * 0.55
    return f"{max(2.0, raw):.1f}em"


def _render_wheelchart(my_day: dict[str, Any]) -> str:
    entries = []
    for index, (activity, value) in enumerate(my_day.items()):
        color = WHEEL_COLORS[index % len(WHEEL_COLORS)]
        label = latex_escape(title_from_key(str(activity)))
        width = _wheel_label_width(label)
        entries.append(f"\t\t{value}/{width}/{color}/{label}")

    return "\n".join(
        [
            "\t" + r"\hspace*{-1em}\wheelchart{3.5em}{1.75em}{%",
            ",\n".join(entries),
            "\t" + r"}",
        ]
    )


def _render_language(language: dict[str, Any]) -> str:
    name = latex_escape(language["language"])
    flag = latex_escape(language.get("flag", "").lower())
    level = language_level(language.get("level"))

    renderer = _LANGUAGE_RENDERERS[bool(flag)]
    return renderer(name, flag, level)


def _render_flag_language(name: str, flag: str, level: int) -> str:
    return rf"\pointskill{{\flag{{{flag}.png}}}}{{{name}}}{{{level}}}"


def _render_plain_language(name: str, flag: str, level: int) -> str:
    return rf"\pointskill{{}}{{{name}}}{{{level}}}"


def _render_experience_slice(entries: list[dict[str, Any]]) -> str:
    items = []
    for entry in entries:
        items.extend(_render_experience_items(entry))
    return "\n".join(item for item in items if item)


def _render_experience_items(entry: dict[str, Any]) -> list[str]:
    projects = entry.get("projects")

    if not projects:
        date_range = format_date_range(entry.get("start"), entry.get("end"))
        employer = latex_escape(str(entry.get("employer") or ""))
        title = latex_escape(str(entry.get("role") or ""))
        body = _render_description(entry.get("description") or [])
        return [_make_cvitem(date_range, title, employer, body)]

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

    items = []
    for p, start, end in reversed(dated):
        role = p.get("role") or entry_role or ""
        title = latex_escape(str(role))
        employer_label = str(entry.get("employer") or "")
        project_name = p.get("project")
        if project_name:
            employer_label = f"{employer_label} — {project_name}"
        employer = latex_escape(employer_label)
        date_range = format_date_range(start, end)
        body = _render_description(p.get("description") or [])
        items.append(_make_cvitem(date_range, title, employer, body))
    return items


def _make_cvitem(date_range: str, title: str, employer: str, body: str) -> str:
    return "\n".join([
        "\t" + r"\cvitem{" + date_range + r"}{" + title + r"}{" + employer + r"}{",
        indent(body, 2),
        "\t" + r"}",
    ])


def _render_description(description: list[str]) -> str:
    return "\n".join(latex_escape(item) for item in description)


def _render_latex_education_section(data: dict[str, Any]) -> str:
    education = data.get("education") or []
    if not education:
        return ""

    return "\n".join(
        [
            "",
            r"\cvsection{Education}",
            r"\begin{cvtable}[3]",
            _render_latex_education(education),
            r"\end{cvtable}",
        ]
    )


def _render_latex_education(education: list[dict[str, Any]]) -> str:
    items = [_render_latex_education_item(entry) for entry in reversed(education)]
    return "\n".join(items)


def _render_latex_education_item(entry: dict[str, Any]) -> str:
    date_range = format_date_range(entry.get("start"), entry.get("end"))
    degree = latex_escape(entry.get("degree", ""))
    institution = latex_escape(str(entry.get("institution") or ""))
    body = _render_description(entry.get("description") or [])

    return "\n".join(
        [
            "\t" + rf"\cvitem{{{date_range}}}{{{degree}}}{{{institution}}}{{",
            indent(body, 2),
            "\t" + r"}",
        ]
    )


_LANGUAGE_RENDERERS: dict[bool, Callable[[str, str, int], str]] = {
    True: _render_flag_language,
    False: _render_plain_language,
}

_BACK_SIDEBAR_RENDERERS: tuple[Callable[[dict[str, Any]], list[str]], ...] = (
    _render_latex_my_day_sidebar,
    _render_latex_languages_sidebar,
)

_LINK_ICONS: dict[str, str] = {
    "linkedin": "linkedin",
    "github": "github",
    "twitter": "x-twitter",
    "x-twitter": "x-twitter",
    "orcid": "orcid",
    "website": "globe",
    "homepage": "globe",
}


def _render_personal_links(links: dict[str, Any]) -> str:
    lines = []
    for platform, url in links.items():
        icon = _LINK_ICONS.get(platform, "link")
        lines.append(rf"\cvcustomdata{{\faIcon{{{icon}}}}}{{\url{{{url}}}}}")
    return "\n".join(lines)


_PERSONAL_LATEX_RENDERERS: dict[str, Callable[[Any], str]] = {
    "name": _render_personal_name,
    "title": _render_personal_title,
    "location": _render_personal_location,
    "phone": _render_personal_phone,
    "email": _render_personal_email,
    "links": _render_personal_links,
}
