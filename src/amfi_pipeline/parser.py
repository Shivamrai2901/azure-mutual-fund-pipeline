"""Parse AMFI's NAVAll.txt into clean, typed records.

What the raw file looks like (semicolon-separated, with section lines mixed in):

    Scheme Code;ISIN Div Payout/ ISIN Growth;ISIN Div Reinvestment;Scheme Name;Net Asset Value;Date
    <blank line>
    Open Ended Schemes(Debt Scheme - Banking and PSU Fund)       <- category line (no ';')
    <blank line>
    Some AMC Mutual Fund                                          <- fund house (AMC) line (no ';')
    <blank line>
    119551;INF000A01AB1;INF000A01AB2;Some Fund - Direct - Growth;105.4123;18-Dec-2026   <- data row

Rules your parser must follow (the tests in tests/test_parser.py check each one):
  1. Skip the header line (it starts with "Scheme Code") and blank lines.
  2. A line WITHOUT ';' is a section line:
       - if it contains the word "Schemes", it is a CATEGORY line
         -> remember it as the current category
       - otherwise it is an AMC line -> remember it as the current AMC
  3. A line WITH ';' is a data row with 6 fields. Turn it into a dict with these keys:
       scheme_code   -> int
       isin_growth   -> str, or None if the field is "-" or empty
       isin_reinvest -> str, or None if the field is "-" or empty
       scheme_name   -> str, stripped of extra spaces
       nav           -> float, or None if the field is "N.A." (or anything that is not a number)
       nav_date      -> datetime.date, parsed from the format "18-Dec-2026"
       amc           -> the current AMC
       category      -> the current category
  4. Skip a data row that does not have exactly 6 fields (malformed row) instead of crashing.

Hints: str.strip(), str.split(";"), datetime.strptime(value, "%d-%b-%Y").date(),
       try/except ValueError.
"""

from __future__ import annotations

from datetime import date


def parse_nav_text(text: str) -> list[dict]:
    """Parse the full contents of NAVAll.txt and return one dict per scheme row."""
    # TODO(you): implement the rules in the module docstring.
    raise NotImplementedError("parse_nav_text: implement me (see rules above)")


def parse_nav_date(value: str) -> date:
    """Parse an AMFI date such as '18-Dec-2026' into a datetime.date."""
    # TODO(you): one line with datetime.strptime.
    raise NotImplementedError("parse_nav_date: implement me")


def parse_nav_value(value: str) -> float | None:
    """Return the NAV as a float, or None when it is 'N.A.' or not a number."""
    # TODO(you): try float(), return None on ValueError.
    raise NotImplementedError("parse_nav_value: implement me")
