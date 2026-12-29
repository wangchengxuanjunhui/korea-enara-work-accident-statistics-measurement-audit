# -*- coding: utf-8 -*-
"""Generate reconcile_stage3_v03_numbers_kr.py from the v0.2 reconciliation script."""
from pathlib import Path

p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\reconcile_stage3_v02_numbers_kr.py")
s = p.read_text(encoding="utf-8")

repls = [
    ('"""Stage 3 v0.2 numeric, citation, figure and format reconciliation for the Korea measurement audit."""',
     '"""Stage 3 v0.3 numeric, citation, figure and format reconciliation for the Korea measurement audit."""'),
    ('MS = S3 / "Manuscript_draft_v0.2.md"', 'MS = S3 / "Manuscript_draft_v0.3.md"'),
    ('STROBE = S3 / "STROBE_checklist_en_v2_Korea.md"', 'STROBE = S3 / "STROBE_checklist_en_v3_Korea.md"'),
    ('OUTJSON = S3 / "stage3_v02_numbers_reconciliation.json"', 'OUTJSON = S3 / "stage3_v03_numbers_reconciliation.json"'),
    ('OUTMD = S3 / "Numbers_traceability_stage3_v02_Korea.md"', 'OUTMD = S3 / "Numbers_traceability_stage3_v03_Korea.md"'),
    ('chk("D9", "counterfactual vs precise 2024 +3.05 and rounded +3.06", abs((v25/v24-1)*100 - 3.05) < 0.02 and abs((0.6869/0.6665-1)*100 - 3.06) < 0.02, (round((v25/v24-1)*100,3), round((0.6869/0.6665-1)*100,3)))',
     'chk("D9", "counterfactual vs precise 2024 +3.05 and printed 0.67 +2.52", abs((v25/v24-1)*100 - 3.05) < 0.02 and abs((0.6869/0.67-1)*100 - 2.52) < 0.02 and abs((0.6869/0.6665-1)*100 - 3.06) < 0.02, (round((v25/v24-1)*100,3), round((0.6869/0.67-1)*100,3), round((0.6869/0.6665-1)*100,3)))'),
    ('"-2.99%", "0.6869%", "3.06%"]', '"-2.99%", "0.6869%", "2.52%", "0.6511%", "-2.32%"]'),
    ('chk("C9", ">=300 rates 0.4389 vs 0.4989, change -12.03", abs(ge25/gew25*100 - 0.4389) < 0.00005 and abs(ge24/gew24*100 - 0.4989) < 0.00005 and abs((ge25/gew25)/(ge24/gew24)*100 - 100 + 12.03) < 0.03, (round(ge25/gew25*100,4), round(ge24/gew24*100,4), round(((ge25/gew25)/(ge24/gew24)-1)*100,3)))',
     'chk("C9", ">=300 rates 0.4389 vs 0.4989, change -12.02 (full precision)", abs(ge25/gew25*100 - 0.4389) < 0.00005 and abs(ge24/gew24*100 - 0.4989) < 0.00005 and abs((ge25/gew25)/(ge24/gew24)*100 - 100 + 12.0174) < 0.01, (round(ge25/gew25*100,4), round(ge24/gew24*100,4), round(((ge25/gew25)/(ge24/gew24)-1)*100,3)))'),
    ('("2014", "2013", "2014", -10.17, -1.00, -4.09),', '("2014", "2013", "2014", -10.17, -1.00, -4.10),'),
    ('chk("CIT1", "19 references numbered 1-19", ref_nums == list(range(1, 20)), ref_nums)',
     'chk("CIT1", "16 references numbered 1-16", ref_nums == list(range(1, 17)), ref_nums)'),
    ('chk("CIT2", "all references cited and first appearance order 1-19", cited == list(range(1, 20)), cited)',
     'chk("CIT2", "all references cited and first appearance order 1-16", cited == list(range(1, 17)), cited)'),
    ('oem_dois = ["10.1136/oemed-2023-109318", "10.1136/oemed-2022-108773", "10.1136/oemed-2020-106687", "10.1136/oemed-2020-107257", "10.1136/oemed-2021-107856", "10.1136/oemed-2020-106812"]',
     'oem_dois = ["10.1136/oemed-2023-109318", "10.1136/oemed-2020-107257", "10.1136/oemed-2021-107856"]'),
    ('chk("CIT4", "6 OEM self-cites present and cited", oem_in_refs == 6 and all(int(x) >= 6 and int(x) <= 11 for x in cited if 6 <= int(x) <= 11))',
     'chk("CIT4", "3 OEM self-cites at refs 6-8 and all cited", oem_in_refs == 3 and all(x in cited for x in (6, 7, 8)) and not any(d in refs_block for d in ["oemed-2022-108773", "oemed-2020-106687", "oemed-2020-106812"]))'),
    ('chk("ST4", "STROBE v2 points to v0.2 and 275 lines", "Manuscript_draft_v0.2.md" in strobe_text and "275 lines" in strobe_text and "lines 263-275" in strobe_text)',
     'chk("ST4", "STROBE v3 points to v0.3 and 273 lines", "Manuscript_draft_v0.3.md" in strobe_text and "273 lines" in strobe_text and "lines 261-273" in strobe_text and "Manuscript_draft_v0.2.md" not in strobe_text)\nchk("ST5", "STROBE v3 official item 12d/12e lettering", "12d | If applicable, describe analytical methods taking account of sampling strategy" in strobe_text and "12e | Describe any sensitivity analyses" in strobe_text)\nchk("ST6", "STROBE v3 component-sum R3 wording", "R3 component-sum denominator" in strobe_text and "R3 size stratification" not in strobe_text)'),
    ('chk("F6", "captions contain corrected 0.9879", "0.9879" in captions and "0.9880" not in captions)',
     'chk("F6", "captions contain corrected 0.9879 and -4.10", "0.9879" in captions and "0.9880" not in captions and "-4.10" in captions and "-4.09" not in captions)'),
]

for a, b in repls:
    if a not in s:
        raise SystemExit("old string not found: " + a[:100])
    s = s.replace(a, b)

# Add new v0.3 checks just before the summary computation
marker = 'npass = sum(1 for c in checks if c["ok"])'
extra = r'''
# ---------------------------------------------------------------------------
# v0.3 Gate B revision checks
# ---------------------------------------------------------------------------
# 2018 denominator decomposition from the 2018 annual report
v17, v18 = 89848, 102305
d17, d18 = 18560142, 19073438
r17, r18 = v17 / d17 * 100, v18 / d18 * 100
chk("V18_1", "2018 insured 19,073,438 vs 18,560,142 = +513,296 (+2.77%)", d18 - d17 == 513296 and abs((d18/d17-1)*100 - 2.77) < 0.01)
chk("V18_2", "2018 recomputed rates 0.4841 and 0.5364", abs(r17 - 0.4841) < 0.00005 and abs(r18 - 0.5364) < 0.00005, (round(r17, 5), round(r18, 5)))
chk("V18_3", "2018 victim effect +13.86 and denominator effect -2.69 and net +10.80", abs((v18/v17-1)*100 - 13.86) < 0.02 and abs((1/(d18/d17)-1)*100 + 2.69) < 0.02 and abs((r18/r17-1)*100 - 10.80) < 0.02)
for t in ["19,073,438", "18,560,142", "2.77%", "0.4841%", "0.5364%", "+10.80%", "-2.69%"]:
    chk("V18_T_" + t, f"2018 decomposition token {t} in manuscript", t in text)
chk("V18_no_superlative", "no 'largest single-year' claim remains", "largest single-year" not in text and "second-largest" not in text)

# Component-sum denominator sensitivity (R3)
cs_2025 = v25 / 22597776 * 100
cs_change = (cs_2025 / r24 - 1) * 100
chk("R3c_1", "component-sum 2025 rate 0.6511", abs(cs_2025 - 0.6511) < 0.00005, round(cs_2025, 5))
chk("R3c_2", "component-sum change -2.32 vs 2024", abs(cs_change + 2.32) < 0.02, round(cs_change, 4))
chk("R3c_3", "Table 3 component-sum row and token", "| 2025 rate with component-sum denominator (%) | - | 0.6511 | -2.32 vs 2024 |" in text)

# Other v0.3 corrections
for t in ["2002 accident fatality rate is on the revised basis", "printed 1.30 per 10,000",
          "2002 and 2003 reports came from",
          "Treat the printed cell as a hard break", "pre-specified as 0.2 percentage points",
          "DeepSeek Harness", "within the databases searched we identified no study",
          "Supplementary Table S1", "coal mining and quarrying", "138.29%", "4.61%", "7,411", "1,520",
          "2,102", "377", "not in the earlier annual reports"]:
    chk("V3_T_" + t, f"v0.3 token {t} present", t in text)
for t in ["2003 and 2004 reports", "within rounding error", "conventional tolerance", "we found no study",
          "property of the total column", "Holm Ingelsrud", "Lilley", "linkage studies", "conventional"]:
    chk("V3_absent_" + t, f"v0.3 obsolete wording absent: {t}", t not in text)
chk("V3_4.10", "2014 death change -4.10 in Table 4", "1,929 to 1,850 (-4.10%)" in text and "-4.09" not in text)
chk("V3_12.02", "300+ change -12.02 in text and Table 3", "a change of -12.02%" in text and "0.4389 | -12.02%" in text and "-12.03" not in text)
chk("V3_platform_note", "platform note moved to Table 3 note", "The platform-worker note appears in the 2025 report" in text)
chk("V3_injuries_wording", "abstract/conclusions use victims not injuries", "fewer victims" in text and "fewer injuries" not in text and "while victims increased" in text)
chk("V3_ai_disclosure", "AI disclosure names the tool", "(DeepSeek Harness)" in text)

# Supplementary Table S1
s1csv = S3 / "Table_S1_full_series_1998_2025.csv"
s1md = S3 / "Table_S1_full_series_1998_2025.md"
chk("S1_1", "Supplementary Table S1 csv and md exist", s1csv.exists() and s1md.exists())
with open(s1csv, encoding="utf-8", newline="") as f:
    s1rows = list(csv.DictReader(f))
chk("S1_2", "Table S1 has 28 years 1998-2025", len(s1rows) == 28 and [int(r["year"]) for r in s1rows] == list(range(1998, 2026)))
chk("S1_3", "Table S1 values match panel for 2025", abs(float(s1rows[-1]["RATE"]) - 0.65) < 1e-9 and abs(float(s1rows[-1]["DEATHS"]) - 2248) < 1e-9 and abs(float(s1rows[-1]["DISEASE"]) - 33825) < 1e-9 and abs(float(s1rows[-1]["FATAL_RATE_10K"]) - 0.38) < 1e-9)
for r in s1rows:
    y = int(r["year"])
    if abs(float(r["RATE"]) - val("RATE", y)) > 1e-9 or abs(float(r["DEATHS"]) - val("DEATHS", y)) > 1e-9:
        chk("S1_4_" + r["year"], "Table S1 row matches panel", False)
        break
else:
    chk("S1_4", "all Table S1 rows match panel", True)

'''
if marker not in s:
    raise SystemExit("marker not found")
s = s.replace(marker, extra + marker, 1)

# Update summary text lines
s = s.replace('f"> 对账时间：{result[\'generated_at\']} ｜ 稿件：`Manuscript_draft_v0.2.md`（{result[\'manuscript_bytes\']:,} 字节，SHA-256 `{result[\'manuscript_sha256\'][:16]}…`） ｜ STROBE：`STROBE_checklist_en_v2_Korea.md`（{result[\'strobe_bytes\']:,} 字节，SHA-256 `{result[\'strobe_sha256\'][:16]}…`）"',
              'f"> 对账时间：{result[\'generated_at\']} ｜ 稿件：`Manuscript_draft_v0.3.md`（{result[\'manuscript_bytes\']:,} 字节，SHA-256 `{result[\'manuscript_sha256\'][:16]}…`） ｜ STROBE：`STROBE_checklist_en_v3_Korea.md`（{result[\'strobe_bytes\']:,} 字节，SHA-256 `{result[\'strobe_sha256\'][:16]}…`）"')
s = s.replace('"# 韩国产业灾害统计 1998–2025 测量审计 · 阶段 3 v0.2 数字对账与格式核验"',
              '"# 韩国产业灾害统计 1998–2025 测量审计 · 阶段 3 v0.3 数字对账与格式核验"')
s = s.replace('f"- 摘要 {aw} 词（≤250），主文 {mw} 词（≤4,500），关键词 3 个，参考文献 19 条首现顺序 1–19，OEM 本刊自引 6 条（refs 6–11），STROBE Reported {rep}/34（适用项 {rep}/{rep+par}），图件 3 幅嵌入主稿。"',
              'f"- 摘要 {aw} 词（≤250），主文 {mw} 词（≤4,500），关键词 3 个，参考文献 16 条首现顺序 1–16，OEM 本刊自引 3 条（refs 6–8），STROBE Reported {rep}/34（适用项 {rep}/{rep+par}），图件 3 幅嵌入主稿。"')
s = s.replace('"- 指标 8102 2025 年全口径 2,248/22,754,436×10,000=0.9879，印刷 0.99，1514 사고성 사망만인율 872/22,754,436×10,000=0.3832，印刷 0.38，比值 2.6（印刷）与 2.58（复算）。v0.1 原写 0.9880，v0.2 更正为 0.9879。",',
              '"- 指标 8102 2025 年全口径 2,248/22,754,436×10,000=0.9879，印刷 0.99，1514 사고성 사망만인율 872/22,754,436×10,000=0.3832，印刷 0.38，比值 2.6（印刷）与 2.58（复算）。v0.1 原写 0.9880，v0.2 更正为 0.9879。",\n         "- v0.3（门 B 修订）：2018 年分解 19,073,438 对 18,560,142 参保人（+2.77%），复算率 0.4841% 至 0.5364%（+10.80%），分母效应 −2.69%。分项合计分母敏感性 2025 年 0.6511%（−2.32%）。2014 死亡变化改 −4.10%，300 人以上变化改 −12.02%。参考文献 19→16 条，本刊自引 6→3 条。",')
open(p.parent / "reconcile_stage3_v03_numbers_kr.py", "w", encoding="utf-8", newline="\n").write(s)
print("written reconcile_stage3_v03_numbers_kr.py", len(s))

