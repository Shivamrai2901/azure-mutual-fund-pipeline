"""Tests for amfi_pipeline.quality. Same workflow as test_parser.py."""

from datetime import date

import pytest

from amfi_pipeline import EXPECTED_COLUMNS
from amfi_pipeline.quality import duplicate_keys, null_counts, run_all_checks, schema_diff


def make_row(**overrides):
    row = {
        "scheme_code": 100001,
        "isin_growth": "INF000A01AA1",
        "isin_reinvest": None,
        "scheme_name": "Alpha Large Cap Fund - Direct - Growth",
        "nav": 512.77,
        "nav_date": date(2026, 12, 18),
        "amc": "Alpha Sample Mutual Fund",
        "category": "Open Ended Schemes(Equity Scheme - Large Cap Fund)",
    }
    row.update(overrides)
    return row


@pytest.mark.todo
def test_null_counts():
    rows = [make_row(nav=None), make_row(), make_row(nav=None, scheme_name=None)]
    assert null_counts(rows, ["nav", "scheme_name"]) == {"nav": 2, "scheme_name": 1}


@pytest.mark.todo
def test_null_counts_treats_missing_key_as_null():
    row = make_row()
    del row["nav"]
    assert null_counts([row], ["nav"]) == {"nav": 1}


@pytest.mark.todo
def test_duplicate_keys():
    rows = [
        make_row(scheme_code=1),
        make_row(scheme_code=2),
        make_row(scheme_code=1),
        make_row(scheme_code=1),
    ]
    assert duplicate_keys(rows) == [(1, date(2026, 12, 18))]


@pytest.mark.todo
def test_no_duplicates_across_dates():
    rows = [make_row(nav_date=date(2026, 12, 17)), make_row(nav_date=date(2026, 12, 18))]
    assert duplicate_keys(rows) == []


@pytest.mark.todo
def test_schema_diff_matches():
    assert schema_diff([make_row()], EXPECTED_COLUMNS) == {"missing": set(), "unexpected": set()}


@pytest.mark.todo
def test_schema_diff_detects_changes():
    row = make_row(extra_col="x")
    del row["amc"]
    assert schema_diff([row], EXPECTED_COLUMNS) == {"missing": {"amc"}, "unexpected": {"extra_col"}}


@pytest.mark.todo
def test_run_all_checks_passes_clean_batch():
    rows = [make_row(scheme_code=1), make_row(scheme_code=2)]
    assert run_all_checks(rows) == []


@pytest.mark.todo
def test_run_all_checks_reports_every_problem():
    rows = [make_row(scheme_code=1, nav=None), make_row(scheme_code=1)]
    failures = run_all_checks(rows)
    assert any("nav" in f for f in failures)
    assert any("duplicate" in f for f in failures)
