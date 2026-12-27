"""Проверки для исходного файла AISchool. Запустите после analysis.py."""
import json
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
path = root / "data" / "Global_Superstore2.csv"
df = pd.read_csv(path, encoding="cp1252", low_memory=False)
out = root / "reports"
m = json.loads((out / "metrics.json").read_text(encoding="utf8"))
t = pd.read_csv(out / "monthly.csv")
assert len(t) == 48
assert abs(t.profit.sum() - df.Profit.sum()) < .001
assert abs(t.sales.sum() - df.Sales.sum()) < .001
assert t.loc[t.profit.idxmax(),"month"] == "2014-09"
print("OK")
