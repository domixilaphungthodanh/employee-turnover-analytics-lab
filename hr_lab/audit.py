import pandas as pd
from .metrics import GROUPS, summary


def compare(db):
    raw = pd.read_sql_query("SELECT * FROM employees", db)
    valid = raw.Attrition.isin(["Yes", "No"])
    df = raw[valid].copy()
    df["left"] = df.Attrition.eq("Yes")
    for col, name, cuts, labels in [
        ("MonthlyIncome","income_band",[5000,10000],["1. <5000","2. 5000–9999","3. ≥10000"]),
        ("YearsAtCompany","tenure_band",[2,6],["1. 0–1","2. 2–5","3. ≥6"])
    ]:
        df[name] = pd.cut(df[col], [-float("inf"),*cuts,float("inf")],
                          right=False, labels=labels).astype(object).fillna("?")
    tables = {}
    for key, cols in GROUPS.items():
        sql = summary(db, key)
        ref = df.groupby(cols, dropna=False)["left"].agg(n="size", departed="sum").reset_index()
        pd.testing.assert_frame_equal(sql.drop(columns="pct"), ref, check_dtype=False, check_exact=True)
        pd.testing.assert_series_equal(sql.pct, ref.departed / ref.n * 100,
            check_names=False, check_exact=False, atol=1e-8, rtol=0)
        tables[key] = sql
    tables["salary"] = df.groupby("Attrition").MonthlyIncome.agg(["count","mean","median"]).reset_index()
    tables["quality"] = pd.DataFrame({"rows":[len(raw)], "unknown_status":[sum(~valid)],
        "duplicate_ids":[raw.EmployeeNumber.duplicated().sum()], "missing_cells":[raw.isna().sum().sum()]})
    return tables
