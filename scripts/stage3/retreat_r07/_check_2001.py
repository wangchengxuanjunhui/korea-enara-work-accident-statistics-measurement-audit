# -*- coding: utf-8 -*-
import csv
import os
STAGE2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-韩国工作事故统计测量审计"
for root, dirs, files in os.walk(STAGE2):
    for f in files:
        if "annual" in f.lower() and f.endswith(".csv"):
            print(os.path.join(root, f))
p = None
for root, dirs, files in os.walk(STAGE2):
    for f in files:
        if f == "kr_annual_1998_2025_panel.csv":
            p = os.path.join(root, f)
print("panel", p)
rows = list(csv.DictReader(open(p, encoding="utf-8")))
print("cols", list(rows[0].keys()))
for r in rows:
    if r.get("year") in ("2001", "2002", "2003"):
        sc = r.get("series_code", "")
        if "FATAL" in sc or "LT300" in sc:
            print(r.get("year"), sc, r.get("value"), r.get("yoy_printed"), r.get("yoy_recomputed_from_levels"), r.get("yoy_flag"))
