# Azure Mutual Fund Data Pipeline

![CI](https://github.com/Shivamrai2901/azure-mutual-fund-pipeline/actions/workflows/ci.yml/badge.svg)

An end-to-end batch data pipeline on Azure that ingests daily NAV (net asset value) data for
every Indian mutual fund scheme from AMFI, cleans and validates it with PySpark on Databricks, and
models it into a star-schema warehouse for fund performance analysis.

> **Status: in progress.** See [the roadmap](docs/ROADMAP.md) for what is done and what is next.

## Architecture

```mermaid
flowchart LR
    A[AMFI NAVAll.txt<br/>daily, public] -->|ADF Copy| B[(ADLS Gen2<br/>bronze: raw files)]
    B -->|Databricks<br/>PySpark| C[(silver: clean<br/>Delta table)]
    C -->|quality gate<br/>+ aggregations| D[(gold: dim_fund,<br/>fact_nav_daily)]
    D -->|JDBC load| E[(Azure SQL<br/>star schema)]
    E --> F[Analysis queries /<br/>Power BI]
    G[ADF schedule trigger<br/>retries + failure alert] -.orchestrates.-> B
    G -.-> C
    G -.-> D
    G -.-> E
```

**Medallion layers**
- **Bronze**: the raw file exactly as downloaded, partitioned by ingest date, so any day can be reprocessed
- **Silver**: one typed row per scheme per date, with AMC and category attached
- **Gold**: business-ready dimension and fact tables, including daily returns

## Tech stack
| Area | Tools |
|---|---|
| Orchestration | Azure Data Factory (Copy activity, Databricks notebook activities, schedule trigger) |
| Storage | Azure Data Lake Storage Gen2, Delta Lake |
| Processing | Azure Databricks, PySpark |
| Warehouse | Azure SQL Database (star schema) |
| Quality and CI | Python data quality checks, pytest, GitHub Actions, ruff |

## Data quality
Every batch must pass these checks before it reaches gold, or the run fails and an alert fires:
- no nulls in `scheme_code`, `scheme_name`, `nav_date`
- `(scheme_code, nav_date)` is unique
- the schema matches the expected columns (catches upstream format changes)

The rules live in [`src/amfi_pipeline/quality.py`](src/amfi_pipeline/quality.py) and are unit
tested in CI.

## Repository layout
```
.github/workflows/ci.yml     lint + tests on every push
adf/                         ADF pipeline guide and exported JSON
config/                      example config (real config is git-ignored)
docs/ROADMAP.md              build plan and progress
notebooks/                   Databricks notebooks: bronze→silver, silver→gold, gold→SQL
scripts/fetch_nav_local.py   download today's file for local development
sql/                         star schema DDL and analysis queries
src/amfi_pipeline/           parsing and data quality logic shared with the notebooks
tests/                       pytest suite with a synthetic sample file
```

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -m "not todo"            # tests for finished logic
python scripts/fetch_nav_local.py
```

## Data source
NAV data is published publicly by the Association of Mutual Funds in India (AMFI). This project is
for learning and portfolio purposes and is not investment advice.
