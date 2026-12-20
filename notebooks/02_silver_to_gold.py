# Databricks notebook source
# MAGIC %md
# MAGIC # 02 · Silver → Gold (with data quality gate)
# MAGIC 1. Run data quality checks on silver. **If any check fails, stop the notebook** so ADF marks
# MAGIC    the run as failed and the alert fires.
# MAGIC 2. Build gold tables that answer business questions about fund performance.
# MAGIC
# MAGIC Finish `src/amfi_pipeline/quality.py` first: these checks are the same, written in PySpark.

# COMMAND ----------

dbutils.widgets.text("storage_account", "<your-storage-account>")
dbutils.widgets.text("container", "datalake")

account = dbutils.widgets.get("storage_account")
container = dbutils.widgets.get("container")
base = f"abfss://{container}@{account}.dfs.core.windows.net"

silver_path = f"{base}/silver/nav"
gold_fund_path = f"{base}/gold/dim_fund"
gold_daily_path = f"{base}/gold/fact_nav_daily"

# COMMAND ----------

# STEP 1: data quality gate.
# TODO(you): silver = spark.read.format("delta").load(silver_path)
# Checks (mirror quality.py):
#   - nulls in scheme_code, scheme_name, nav_date        -> fail
#   - nulls in nav                                       -> allowed, but log how many
#   - duplicate (scheme_code, nav_date)                  -> fail   (groupBy + count > 1)
#   - schema: expected columns present                   -> fail if missing
# Collect failure messages in a list. At the end:
#   if failures: raise Exception("Data quality failed: " + "; ".join(failures))
# Raising makes the Databricks activity fail in ADF. That is what you want.

# COMMAND ----------

# STEP 2: dim_fund. One row per scheme with its descriptive attributes.
# TODO(you): select scheme_code, scheme_name, amc, category, isin_growth
#            take the latest values per scheme_code (window ordered by nav_date desc, row_number = 1)

# COMMAND ----------

# STEP 3: fact_nav_daily. One row per scheme per date, with the daily return.
# TODO(you):
#   w = Window.partitionBy("scheme_code").orderBy("nav_date")
#   prev_nav    = F.lag("nav").over(w)
#   daily_return = (nav - prev_nav) / prev_nav
# Note: you need at least 2 days of data for returns. Run the pipeline on 2+ days, or backfill
# history from AMFI's NAV history report (ask Claude when you reach this point).

# COMMAND ----------

# STEP 4: write both gold tables as Delta (overwrite is fine for gold at this size).
# TODO(you)
