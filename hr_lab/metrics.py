import pandas as pd

GROUPS = {
    "department": ["Department"], "overtime": ["OverTime"],
    "income": ["income_band"], "tenure": ["tenure_band"],
    "satisfaction": ["JobSatisfaction"], "department_ot": ["Department","OverTime"],
    "tenure_ot": ["tenure_band","OverTime"]
}
BASE = """WITH sample AS (
SELECT *,
 CASE WHEN MonthlyIncome IS NULL THEN '?'
      WHEN MonthlyIncome < 5000 THEN '1. <5000'
      WHEN MonthlyIncome < 10000 THEN '2. 5000–9999' ELSE '3. ≥10000' END income_band,
 CASE WHEN YearsAtCompany IS NULL THEN '?'
      WHEN YearsAtCompany < 2 THEN '1. 0–1'
      WHEN YearsAtCompany < 6 THEN '2. 2–5' ELSE '3. ≥6' END tenure_band
FROM employees WHERE Attrition IN ('Yes','No')) """


def summary(db, key):
    cols = ', '.join(GROUPS[key])
    return pd.read_sql_query(BASE + f"""
        SELECT {cols}, COUNT(*) AS n, SUM(Attrition='Yes') AS departed,
               100.0 * SUM(Attrition='Yes') / NULLIF(COUNT(*),0) AS pct
        FROM sample GROUP BY {cols} ORDER BY {cols}""", db)
