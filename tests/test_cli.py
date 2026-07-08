from __future__ import annotations

from pathlib import Path

import pytest

from resume.cli import parse_args, normalize_format, render


class TestNormalizeFormat:
    @pytest.mark.parametrize(
        ("raw", "canonical"),
        [
            ("latex", "latex"),
            ("tex", "latex"),
            ("markdown", "markdown"),
            ("md", "markdown"),
            ("all", "all"),
        ],
    )
    def test_normalization(self, raw, canonical):
        assert normalize_format(raw) == canonical


class TestRender:
    @pytest.mark.parametrize(
        ("fmt", "expected"),
        [
            ("latex", r"\documentclass"),
            ("markdown", "# Jon Doe"),
        ],
    )
    def test_render_output(self, sample_data, fmt, expected):
        result = render(sample_data, fmt)
        assert expected in result

    def test_invalid_format(self, sample_data):
        with pytest.raises(ValueError, match="Unsupported render format"):
            render(sample_data, "docx")


class TestParseArgs:
    @pytest.mark.parametrize(
        ("argv", "expected_format", "expected_output"),
        [
            (["input.yaml"], "latex", None),
            (["-f", "markdown", "input.yaml"], "markdown", None),
            (["-f", "all", "input.yaml"], "all", None),
            (["input.yaml", "-o", "out.tex"], "latex", Path("out.tex")),
        ],
    )
    def test_argument_parsing(self, argv, expected_format, expected_output):
        args = parse_args(argv)
        assert args.format == expected_format
        assert args.output == expected_output

    def test_source_required(self):
        with pytest.raises(SystemExit):
            parse_args([])
