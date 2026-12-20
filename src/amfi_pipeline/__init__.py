"""Shared, testable logic for the AMFI mutual fund NAV pipeline.

The Databricks notebooks do the same work at scale with PySpark. Keeping the rules here in plain
Python lets you unit-test them locally and in GitHub Actions, without a Spark cluster.
"""

EXPECTED_COLUMNS = (
    "scheme_code",
    "isin_growth",
    "isin_reinvest",
    "scheme_name",
    "nav",
    "nav_date",
    "amc",
    "category",
)
