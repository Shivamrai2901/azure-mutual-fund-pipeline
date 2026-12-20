# Databricks notebook source
# MAGIC %md
# MAGIC # 01 · Bronze → Silver
# MAGIC Read the raw `NAVAll.txt` that ADF landed in the bronze layer, apply the same rules as
# MAGIC `src/amfi_pipeline/parser.py`, and write a clean, typed **Delta** table to silver.
# MAGIC
# MAGIC **Input:** `abfss://<container>@<account>.dfs.core.windows.net/bronze/nav/ingest_date=YYYY-MM-DD/NAVAll.txt`
# MAGIC **Output:** Delta table at `.../silver/nav`, partitioned by `nav_date`
# MAGIC
# MAGIC Finish `parser.py` first: once its tests pass, you know the rules, and this notebook is the
# MAGIC same logic written with PySpark.

# COMMAND ----------

# Parameters: ADF passes ingest_date when it runs this notebook. Defaults let you run it by hand.
dbutils.widgets.text("storage_account", "<your-storage-account>")
dbutils.widgets.text("container", "datalake")
dbutils.widgets.text("ingest_date", "2026-12-20")

account = dbutils.widgets.get("storage_account")
container = dbutils.widgets.get("container")
ingest_date = dbutils.widgets.get("ingest_date")

base = f"abfss://{container}@{account}.dfs.core.windows.net"
bronze_path = f"{base}/bronze/nav/ingest_date={ingest_date}/NAVAll.txt"
silver_path = f"{base}/silver/nav"

# COMMAND ----------

# STEP 1: read the raw file as lines.
# TODO(you): raw = spark.read.text(bronze_path)   -> one column called "value"
# Then display(raw.limit(20)) and look at it. Spot the header, the blank lines, the AMC lines,
# the category lines and the data rows.

# COMMAND ----------

# STEP 2: carry the AMC and category down to each data row.
# This is the hardest step. Spark has no "current value" while looping, so you need a trick:
#   a) add a row number to keep file order:   F.monotonically_increasing_id()
#   b) mark section lines: no ";" in value -> AMC line or category line ("Schemes" in value)
#   c) create columns amc_marker / category_marker that are null except on section lines
#   d) fill them forward with a window:
#        w = Window.orderBy("row_id").rowsBetween(Window.unboundedPreceding, 0)
#        F.last("amc_marker", ignorenulls=True).over(w)
# TODO(you): implement a) to d). Ask Claude if you get stuck: explain what you tried first.

# COMMAND ----------

# STEP 3: keep only data rows and split them into typed columns.
# TODO(you):
#   - filter rows that contain ";" and do not start with "Scheme Code"
#   - parts = F.split("value", ";")  and check F.size(parts) == 6
#   - scheme_code  -> parts[0] cast to int
#   - isin_growth / isin_reinvest -> null when "-" or ""   (F.when / F.nullif)
#   - scheme_name  -> F.trim(parts[3])
#   - nav          -> parts[4] cast to double ("N.A." becomes null automatically)
#   - nav_date     -> F.to_date(parts[5], "dd-MMM-yyyy")

# COMMAND ----------

# STEP 4: write to silver as Delta, partitioned by nav_date. Make the write idempotent, so
# rerunning the same day replaces that day instead of duplicating it.
# TODO(you): look up Delta "replaceWhere" or MERGE. Start simple:
#   (silver_df.write.format("delta")
#       .mode("overwrite")
#       .option("replaceWhere", f"nav_date = '<date>'")
#       .partitionBy("nav_date")
#       .save(silver_path))

# COMMAND ----------

# STEP 5: sanity check. Row count, null NAV count, distinct AMCs. Compare with the raw line count.
# TODO(you)
