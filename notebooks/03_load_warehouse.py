# Databricks notebook source
# MAGIC %md
# MAGIC # 03 · Gold → Azure SQL (star schema)
# MAGIC Load the gold Delta tables into the star schema in Azure SQL Database
# MAGIC (`sql/01_create_star_schema.sql`), so analysts and Power BI can query it with plain SQL.

# COMMAND ----------

dbutils.widgets.text("storage_account", "<your-storage-account>")
dbutils.widgets.text("container", "datalake")
dbutils.widgets.text("sql_server", "<your-server>.database.windows.net")
dbutils.widgets.text("sql_database", "fund_dw")

# COMMAND ----------

# STEP 1: connection. NEVER hard-code a password in a notebook that goes to GitHub.
# TODO(you): create a Databricks secret scope backed by Azure Key Vault, then:
#   user = dbutils.secrets.get(scope="kv", key="sql-user")
#   pwd  = dbutils.secrets.get(scope="kv", key="sql-password")
#   jdbc_url = f"jdbc:sqlserver://{server}:1433;database={db};encrypt=true;loginTimeout=30"

# COMMAND ----------

# STEP 2: load dim_fund first, then dim_date, then fact_nav_daily (facts reference dimensions).
# TODO(you): df.write.format("jdbc").option("url", jdbc_url).option("dbtable", "dbo.dim_fund")
#            .option("user", user).option("password", pwd).mode("overwrite").save()
# Think about it: "overwrite" drops and recreates the table. Is that OK for facts? What would you
# do instead for a table that grows every day? (Hint: append only the new date, or a staging
# table + MERGE in SQL.)

# COMMAND ----------

# STEP 3: verify. Query row counts back over JDBC and compare them with the gold tables.
# TODO(you)
