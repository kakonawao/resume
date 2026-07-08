from __future__ import annotations


class TestMarkdownOutput:
    def test_heading(self, markdown_output):
        assert "# Jon Doe" in markdown_output
        assert "## Software Engineer" in markdown_output

    def test_contact(self, markdown_output):
        assert "*Dublin, IE*" in markdown_output
        assert "*+353555123456*" in markdown_output
        assert "*john.doe@email.com*" in markdown_output

    def test_sections_present(self, markdown_output):
        assert "## Summary" in markdown_output
        assert "## Skills" in markdown_output
        assert "## Languages" in markdown_output
        assert "## Experience" in markdown_output
        assert "## Education" in markdown_output

    def test_experience_rendered(self, markdown_output):
        assert "### Burger Flipper" in markdown_output
        assert "*McDonald's*" in markdown_output
        assert "Flipped burgers." in markdown_output
        assert "### Customer Service" in markdown_output
        assert "Dealt with angry customers." in markdown_output

    def test_education_rendered(self, markdown_output):
        assert "### BSc. Burger Flipping - University of Burgers" in markdown_output
        assert "Graduated with honours" in markdown_output

    def test_skills_rendered(self, markdown_output):
        assert "**Languages:** C++" in markdown_output
        assert "**Data:** PostgreSQL" in markdown_output

    def test_languages_rendered(self, markdown_output):
        assert "- English: 5" in markdown_output
        assert "- French: 2" in markdown_output

    def test_summary_rendered(self, markdown_output):
        assert "Experienced in doing work." in markdown_output
