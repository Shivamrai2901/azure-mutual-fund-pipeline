"""Download today's NAVAll.txt to data/raw/ for local development.

In production, Azure Data Factory's Copy activity does this download into ADLS Gen2 (bronze layer).
This helper only exists so you can get a real file on your laptop and test your parser against it.

Usage:
    python scripts/fetch_nav_local.py
    python scripts/fetch_nav_local.py --url https://www.amfiindia.com/spages/NAVAll.txt
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

import requests

DEFAULT_URL = "https://www.amfiindia.com/spages/NAVAll.txt"


def download(url: str, out_dir: Path) -> Path:
    response = requests.get(url, timeout=60)
    response.raise_for_status()

    target = out_dir / f"ingest_date={date.today().isoformat()}" / "NAVAll.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(response.text, encoding="utf-8")
    return target


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--url", default=DEFAULT_URL)
    ap.add_argument("--out", default="data/raw", type=Path)
    args = ap.parse_args()

    path = download(args.url, args.out)
    lines = path.read_text(encoding="utf-8").count("\n")
    print(f"Saved {path} ({lines:,} lines)")


if __name__ == "__main__":
    main()
