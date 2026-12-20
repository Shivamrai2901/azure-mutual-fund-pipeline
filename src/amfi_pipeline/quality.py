"""Data quality checks that run before data moves to the next layer.

A pipeline that loads bad data silently is worse than one that fails loudly. These checks decide
whether a batch is safe to promote from silver to gold. The same ideas appear in the PySpark
notebook (02_silver_to_gold.py); here they run on plain Python records so they are easy to test.

The tests in tests/test_quality.py describe exactly what each function must return.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence

from amfi_pipeline import EXPECTED_COLUMNS

REQUIRED_COLUMNS = ("scheme_code", "scheme_name", "nav", "nav_date")
KEY_COLUMNS = ("scheme_code", "nav_date")


def null_counts(rows: Sequence[dict], columns: Iterable[str]) -> dict[str, int]:
    """Count rows where each column is missing or None.

    Example: null_counts([{"nav": None}, {"nav": 10.0}], ["nav"]) -> {"nav": 1}
    """
    # TODO(you): loop over rows; row.get(col) is None counts as null.
    raise NotImplementedError("null_counts: implement me")


def duplicate_keys(rows: Sequence[dict], key_columns: Sequence[str] = KEY_COLUMNS) -> list[tuple]:
    """Return each key (as a tuple) that appears more than once, in first-seen order.

    One scheme should have one NAV per date, so (scheme_code, nav_date) must be unique.
    """
    # TODO(you): build the key tuple per row and count with a dict or collections.Counter.
    raise NotImplementedError("duplicate_keys: implement me")


def schema_diff(rows: Sequence[dict], expected: Sequence[str] = EXPECTED_COLUMNS) -> dict[str, set]:
    """Compare the columns present in the rows with the expected schema.

    Returns {"missing": {...}, "unexpected": {...}}. Both sets are empty when the schema matches.
    Use the union of keys across all rows as "present".
    """
    # TODO(you): set operations (expected - present, present - expected).
    raise NotImplementedError("schema_diff: implement me")


def run_all_checks(rows: Sequence[dict]) -> list[str]:
    """Run every check and return a list of human-readable failure messages.

    An empty list means the batch passed. Fail when:
      - the schema has missing or unexpected columns
      - any REQUIRED_COLUMNS has nulls
      - any KEY_COLUMNS combination is duplicated
    """
    # TODO(you): call the three functions above and build messages like
    #   "nulls in nav: 3 rows" or "duplicate keys: 2"
    raise NotImplementedError("run_all_checks: implement me")
