"""The target for v0. Run with: python3 -m pytest

The ad text here is made up, so the tests do not copy real job ads.
"""
from reader import read_ad


def test_finds_skills_and_flags_them():
    ad = "You need SQL and Python. Power BI is required."
    assert dict(read_ad(ad)) == {"SQL": "have", "Python": "have", "Power BI": "gap"}


def test_ignores_upper_and_lower_case():
    assert read_ad("PYTHON") == [("Python", "have")]


def test_java_is_not_found_inside_javascript():
    assert read_ad("Strong JavaScript needed") == [("JavaScript", "partial")]


def test_finds_skills_with_symbols():
    assert dict(read_ad("C++, CI/CD.")) == {"C++": "gap", "CI/CD": "gap"}


def test_most_mentioned_skill_comes_first():
    ad = "Linux is useful. Python daily: Python scripts and Python tools."
    assert read_ad(ad) == [("Python", "have"), ("Linux", "partial")]


def test_skill_missing_from_my_list_is_a_gap():
    assert read_ad("Experience in risk management") == [("Risk management", "gap")]


def test_ad_with_no_known_skills_returns_nothing():
    assert read_ad("A friendly team player with a degree") == []
