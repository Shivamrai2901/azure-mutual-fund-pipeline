# Build roadmap

Work top to bottom. Each phase lists what to build, what you'll learn, and how to know you're done.
Tick boxes as you go and commit after every phase, so your GitHub history shows steady progress.

**How to use Claude while building:** try first, then ask. Share the error message, the code you
wrote, and what you expected. You'll learn far more than from copying a finished answer.

---

## Phase 0 · Setup (today)
- [ ] Create the GitHub repo `azure-mutual-fund-pipeline` (public) and push this skeleton
- [ ] Confirm the **CI** tab on GitHub shows a green check
- [ ] Locally: `python -m venv .venv`, activate it, `pip install -r requirements.txt`
- [ ] Run `pytest -m "not todo"` (3 tests pass) and `pytest -m todo` (17 fail: that's your work)
- [ ] Run `python scripts/fetch_nav_local.py` and open the file in `data/raw/`

**Learn:** virtual environments, pytest markers, how CI runs your tests on every push.

## Phase 1 · Parsing rules in plain Python
- [ ] Implement `parse_nav_date`, `parse_nav_value`, then `parse_nav_text` in `src/amfi_pipeline/parser.py`
- [ ] Make every test in `tests/test_parser.py` pass, then remove their `@pytest.mark.todo`
- [ ] Run your parser on the real file from Phase 0: how many rows? how many null NAVs?

**Learn:** turning a messy real-world file into typed records; test-driven development.
**Done when:** CI is green with the parser tests enforced.

## Phase 2 · Data quality checks
- [ ] Implement the four functions in `src/amfi_pipeline/quality.py`
- [ ] Make `tests/test_quality.py` pass, remove the `todo` marks

**Learn:** null checks, uniqueness on a business key, schema drift. Interviewers ask about these.
**Done when:** all 20 tests run in CI and pass.

## Phase 3 · Azure resources (Day 1 morning)
- [ ] Resource group `rg-amfi-pipeline` in Central India (or your nearest region)
- [ ] Storage account with **hierarchical namespace enabled** (that makes it ADLS Gen2), container `datalake`
- [ ] Azure Databricks workspace (Standard or Premium; Premium is needed for some security features)
- [ ] Azure Data Factory
- [ ] Set a **budget alert** on the subscription before running anything

**Learn:** what each service is for and how they connect (identity and access is the tricky part).

## Phase 4 · Ingest with ADF (Day 1)
- [ ] Follow `adf/README.md` steps 1 to 3, with only the Copy activity for now
- [ ] Run it manually: the file appears under `bronze/nav/ingest_date=.../`

## Phase 5 · Transform with PySpark (Day 1)
- [ ] Import `notebooks/01_bronze_to_silver.py` into Databricks and complete steps 1 to 5
- [ ] Silver row count matches what your Python parser gave on the same file

**Learn:** PySpark DataFrames, window functions (forward fill), Delta Lake, partitioning, idempotent writes.

## Phase 6 · Quality gate + gold (Day 2)
- [ ] Complete `notebooks/02_silver_to_gold.py`
- [ ] Break the data on purpose (e.g. duplicate a row) and confirm the notebook fails

## Phase 7 · Warehouse (Day 2)
- [ ] Azure SQL Database (serverless tier, auto-pause on), finish and run `sql/01_create_star_schema.sql`
- [ ] Complete `notebooks/03_load_warehouse.py` using a Key Vault-backed secret scope
- [ ] Write `sql/02_analysis_queries.sql` with 3 to 5 queries

## Phase 8 · Orchestrate (Day 2)
- [ ] Chain all activities in ADF, add retries, the daily trigger and the failure alert
- [ ] Export the pipeline JSON into `adf/`

## Phase 9 · Show it (Day 2 evening)
- [ ] Add screenshots to `docs/images/`: ADF run history, Databricks output, SQL query results
- [ ] Update the README status table and "What I learned" section
- [ ] Ask Claude to update your resume bullets from "Building..." to finished wording
