-- Star schema for fund performance analysis (Azure SQL Database).
--
--              dim_date
--                 |
--   dim_fund --- fact_nav_daily
--
-- One fact row = one scheme's NAV on one date. Dimensions describe the "who" and "when".
-- Keys, grain and a few columns are given. The TODOs are yours: decide data types and add the
-- missing columns. Be ready to explain in an interview why each column sits where it does.

-- -----------------------------------------------------------------------------
-- Dimension: fund (one row per scheme)
-- -----------------------------------------------------------------------------
CREATE TABLE dbo.dim_fund (
    fund_key      INT IDENTITY(1,1) PRIMARY KEY,   -- surrogate key (why not use scheme_code?)
    scheme_code   INT           NOT NULL UNIQUE,   -- natural key from AMFI
    scheme_name   NVARCHAR(300) NOT NULL
    -- TODO(you): amc, category, isin_growth, isin_reinvest
    -- TODO(you): plan_type ('Direct' / 'Regular') and option ('Growth' / 'IDCW'),
    --            derived from scheme_name in notebook 02. Useful for analysis.
);

-- -----------------------------------------------------------------------------
-- Dimension: date (one row per calendar day)
-- -----------------------------------------------------------------------------
CREATE TABLE dbo.dim_date (
    date_key   INT  PRIMARY KEY,   -- yyyymmdd, e.g. 20261218
    full_date  DATE NOT NULL
    -- TODO(you): year, quarter, month, month_name, day_of_week, is_weekend
);

-- -----------------------------------------------------------------------------
-- Fact: daily NAV (grain = one scheme per date)
-- -----------------------------------------------------------------------------
CREATE TABLE dbo.fact_nav_daily (
    fund_key  INT NOT NULL REFERENCES dbo.dim_fund(fund_key),
    date_key  INT NOT NULL REFERENCES dbo.dim_date(date_key)
    -- TODO(you): nav, daily_return
    -- TODO(you): primary key on (fund_key, date_key). Why does this enforce the grain?
);

-- TODO(you), later: sql/02_analysis_queries.sql with 3 to 5 queries that show the model works,
-- e.g. top 10 funds by 30-day return per category, or average daily return by AMC.
