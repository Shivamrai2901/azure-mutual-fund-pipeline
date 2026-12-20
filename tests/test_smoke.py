"""Always-on checks that keep CI green while the real logic is still being written."""

from pathlib import Path

from amfi_pipeline import EXPECTED_COLUMNS, parser, quality


def test_modules_import():
    assert callable(parser.parse_nav_text)
    assert callable(quality.run_all_checks)


def test_expected_schema_is_defined():
    assert "scheme_code" in EXPECTED_COLUMNS
    assert "nav_date" in EXPECTED_COLUMNS
    assert set(quality.REQUIRED_COLUMNS) <= set(EXPECTED_COLUMNS)


def test_sample_file_exists():
    sample = Path(__file__).parent / "data" / "sample_NAVAll.txt"
    assert sample.read_text(encoding="utf-8").startswith("Scheme Code;")
