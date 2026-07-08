from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from resume.cli import render_resume
from resume.text import render_markdown

SAMPLE = Path(__file__).resolve().parent / "sample.yaml"


@pytest.fixture(scope="session")
def sample_data() -> dict:
    with SAMPLE.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


@pytest.fixture(scope="class")
def latex_output(sample_data) -> str:
    return render_resume(sample_data)


@pytest.fixture(scope="class")
def markdown_output(sample_data) -> str:
    return render_markdown(sample_data)
