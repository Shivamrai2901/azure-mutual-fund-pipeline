# Azure Data Factory pipeline

You build the pipeline in the ADF Studio UI. When it works, export it (**Manage → ARM template →
Export**, or link ADF to this GitHub repo with **Git configuration**) so the JSON lives here and
recruiters can see it.

## Target pipeline: `pl_amfi_nav_daily`

```
[Copy: AMFI → bronze] → [Notebook 01: bronze→silver] → [Notebook 02: quality + gold] → [Notebook 03: load SQL]
                                                                    │ on failure
                                                                    ▼
                                                              [Alert / email]
```

### 1. Linked services (connections)
| Name | Type | Points to |
|---|---|---|
| `ls_http_amfi` | HTTP | `https://www.amfiindia.com` (anonymous auth) |
| `ls_adls` | Azure Data Lake Storage Gen2 | your storage account (use managed identity) |
| `ls_databricks` | Azure Databricks | your workspace (job cluster or existing small cluster) |

### 2. Datasets
- `ds_amfi_navall`: HTTP, delimited text or binary, relative URL `spages/NAVAll.txt`
- `ds_bronze_nav`: ADLS Gen2, **binary**, folder built from a parameter:
  `bronze/nav/ingest_date=@{formatDateTime(utcNow(), 'yyyy-MM-dd')}`

Question to answer yourself: why copy as **binary** instead of parsing in ADF? (Hint: bronze keeps
the file exactly as received, so you can always reprocess it.)

### 3. Activities
1. **Copy data**: `ds_amfi_navall` → `ds_bronze_nav`
2. **Notebook** `01_bronze_to_silver`, base parameter `ingest_date` = the same date expression
3. **Notebook** `02_silver_to_gold`
4. **Notebook** `03_load_warehouse`

Connect them with green **On success** arrows.

### 4. Reliability (this is your resume bullet, so do all of it)
- **Retries**: on each activity set *Retry* = 2 and *Retry interval* = 60 seconds
- **Trigger**: a *Schedule* trigger, daily (AMFI publishes in the evening IST, so pick a time
  after that)
- **Failure alert**: either
  - an Azure Monitor alert rule on *Pipeline failed runs* that emails you, or
  - a **Web** activity on the red **On failure** path that calls a Logic App to send an email

### 5. Cost safety
- Use a **job cluster** (or a single-node cluster with auto-termination at 15 minutes)
- Disable the trigger when you are not demoing it
- Delete the resource group when you are completely done
