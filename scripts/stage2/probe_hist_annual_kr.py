# -*- coding: utf-8 -*-
"""Probe historical annual reports for break-register keywords and key summary numbers."""
import pathlib

BASE = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage2\_cache")
KWS = ["2014.7.1", "14.7.1", "2015", "2018.1.1", "18.1.1", "출퇴근", "사업장외", "사업장 밖", "1년 경과", "체육", "폭력"]
for nm in ["2010", "2013", "2014", "2015", "2018", "2019", "2021", "2024"]:
    t = (BASE / f"kr_att_{nm}_annual_text.txt").read_text(encoding="utf-8")
    hits = {k: t.count(k) for k in KWS if t.count(k)}
    print("=" * 20, nm, len(t), hits)
    for k in hits:
        i = t.find(k)
        seg = t[max(0, i - 120):i + 160].replace("\n", " ")
        print(f"   [{k}] {seg}")
