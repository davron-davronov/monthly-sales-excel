from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "Global_Superstore2.csv"
df = pd.read_csv(path, encoding="cp1252", low_memory=False)
print("Размер таблицы", df.shape)

date = pd.to_datetime(df["Order Date"], format="%d-%m-%Y")
assert df[["Sales", "Profit"]].notna().all().all()
df["month"] = date.dt.strftime("%Y-%m")
df["year"] = date.dt.year

# Маржу за год считаем из сумм, поскольку объём продаж по месяцам разный.
def totals(period):
    table = df.groupby(period).agg(sales=("Sales","sum"), profit=("Profit","sum"))
    assert (table.sales > 0).all()
    table["margin_pct"] = 100 * table.profit / table.sales
    return table

monthly = totals("month")
years = totals("year")
print(years.round(2))
assert abs(monthly.profit.sum() - years.profit.sum()) < .0001
tables = {"monthly":monthly, "years":years}
metrics = {"Месяцы":len(monthly), "Продажи":monthly.sales.sum(),
           "Прибыль":monthly.profit.sum(), "Лучший месяц":monthly.profit.idxmax(),
           "Минимум прибыли":monthly.profit.idxmin()}

import json
out = ROOT / "reports"
out.mkdir(exist_ok=True)
for name, table in tables.items():
    table.to_csv(out / (name + ".csv"), encoding="utf-8-sig")
result = {}
for key, value in metrics.items():
    if hasattr(value, "item"):
        value = value.item()
    result[key] = round(value, 3) if isinstance(value, float) else value
(out / "metrics.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
print(result)
