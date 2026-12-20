"""Tests for amfi_pipeline.parser.

Workflow: implement a function, run `pytest -m todo -v` locally, and once a test passes,
delete its @pytest.mark.todo so CI enforces it from then on.

The sample file in tests/data is synthetic: the fund names and codes are made up, but the layout
matches the real NAVAll.txt.
"""

from datetime import date
from pathlib import Path

import pytest

from amfi_pipeline.parser import parse_nav_date, parse_nav_text, parse_nav_value

SAMPLE = (Path(__file__).parent / "data" / "sample_NAVAll.txt").read_text(encoding="utf-8")


@pytest.mark.todo
def test_parse_nav_date():
    assert parse_nav_date("18-Dec-2026") == date(2026, 12, 18)


@pytest.mark.todo
def test_parse_nav_value_number():
    assert parse_nav_value("105.4123") == pytest.approx(105.4123)


@pytest.mark.todo
def test_parse_nav_value_not_available():
    assert parse_nav_value("N.A.") is None


@pytest.mark.todo
def test_skips_header_blank_lines_and_malformed_rows():
    rows = parse_nav_text(SAMPLE)
    # 4 valid data rows; the header, section lines, blank lines and malformed row are skipped
    assert len(rows) == 4


@pytest.mark.todo
def test_first_row_is_fully_typed():
    row = parse_nav_text(SAMPLE)[0]
    assert row == {
        "scheme_code": 100001,
        "isin_growth": "INF000A01AA1",
        "isin_reinvest": "INF000A01AA2",
        "scheme_name": "Alpha Banking & PSU Debt Fund - Direct - Growth",
        "nav": pytest.approx(105.4123),
        "nav_date": date(2026, 12, 18),
        "amc": "Alpha Sample Mutual Fund",
        "category": "Open Ended Schemes(Debt Scheme - Banking and PSU Fund)",
    }


@pytest.mark.todo
def test_missing_isin_becomes_none():
    rows = parse_nav_text(SAMPLE)
    assert rows[1]["isin_reinvest"] is None  # "-" in the file
    assert rows[2]["isin_reinvest"] is None  # empty in the file


@pytest.mark.todo
def test_scheme_name_is_stripped():
    rows = parse_nav_text(SAMPLE)
    assert rows[1]["scheme_name"] == "Alpha Banking & PSU Debt Fund  - Regular - IDCW"


@pytest.mark.todo
def test_not_available_nav_becomes_none():
    rows = parse_nav_text(SAMPLE)
    assert rows[2]["nav"] is None


@pytest.mark.todo
def test_amc_and_category_carry_forward():
    rows = parse_nav_text(SAMPLE)
    assert rows[2]["amc"] == "Beta Sample Mutual Fund"
    assert rows[3]["amc"] == "Alpha Sample Mutual Fund"
    assert rows[3]["category"] == "Open Ended Schemes(Equity Scheme - Large Cap Fund)"
