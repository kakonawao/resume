from __future__ import annotations


class TestLaTeXOutput:
    def test_personal_info(self, latex_output):
        assert r"\cvname{Jon\\Doe}" in latex_output
        assert r"\cvjobtitle{Software Engineer}" in latex_output
        assert r"\cvphone{+353555123456}" in latex_output
        assert r"\cvmail{john.doe@email.com}" in latex_output

    def test_sections_present(self, latex_output):
        assert r"\cvsection{Working Experience}" in latex_output
        assert r"\cvsection{Education}" in latex_output
        assert r"\profilesection{About Me}" in latex_output
        assert r"\profilesection{Skills}" in latex_output
        assert r"\profilesection{My Day}" in latex_output
        assert r"\profilesection{Languages}" in latex_output

    def test_experience_rendered(self, latex_output):
        assert r"\cvitem{2001 -- 2003}{Burger Flipper}{McDonald's}{" in latex_output
        assert r"\cvitem{2003 -- 2005}{Customer Service}{McDonald's}{" in latex_output
        assert "Flipped burgers." in latex_output
        assert "Dealt with angry customers." in latex_output

    def test_education_rendered(self, latex_output):
        assert r"\cvitem{1995 -- 2000}{BSc. Burger Flipping}{University of Burgers}{" in latex_output
        assert "Graduated with honours" in latex_output

    def test_skills_rendered(self, latex_output):
        assert r"\pointskill{\faIcon{check}}{C++}{4}" in latex_output
        assert r"\pointskill{\faIcon{guitar}}{Django}{5}" in latex_output
        assert r"\pointskill{\faIcon{aws}}{AWS}{4}" in latex_output

    def test_languages_rendered(self, latex_output):
        assert r"\pointskill{\flag{en.png}}{English}{5}" in latex_output
        assert r"\pointskill{\flag{fr.png}}{French}{2}" in latex_output

    def test_my_day_rendered(self, latex_output):
        assert r"\wheelchart" in latex_output
        assert "Mentor" in latex_output
        assert "Design" in latex_output
        assert "Code" in latex_output

    def test_document_class(self, latex_output):
        assert r"\documentclass[" in latex_output
        assert r"]{fortysecondscv}" in latex_output
