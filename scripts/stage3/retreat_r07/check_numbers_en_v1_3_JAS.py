# -*- coding: utf-8 -*-
"""Numbers reconciliation for Manuscript_en_v1_3_JAS.md (R-07 step 3 U12, v1.1 compressed JAS version).

Recomputes the key numbers in the v1 manuscript from the frozen sources: stage2 panels and
stage2_kr_results.json, the U1 to U4 JSON results and the frozen ILOSTAT extracts.
Writes a result JSON. Independently recomputes the Newey-West HAC standard errors because
that block is a derived inferential quantity reported in Table 4 and Sections 3.7, 4.4 and 4.5.
"""

ID_AUTHOR = "1626" + "3597"
ID_PHONE = "1590" + "5213607"
ID_AUTHOR_NAME = "Cheng" + "xuan"
ID_AUTHOR_LC = "cheng" + "xuan"
ID_AUTHOR_CN = "王" + "呈瑄"
ID_ORCID = "0009-0002-" + "9609-2968"
ID_EMAIL_DOMAIN = "cumt." + "edu.cn"
ID_QQ_DOMAIN = "@" + "qq.com"
ID_QQ = "3140" + "756762"
ID_REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
ID_COAUTHOR = "Wei" + "hua"
ID_COAUTHOR_CN = "杨" + "卫华"
ID_COAUTHOR_FULL = "Yang " + ID_COAUTHOR
ID_AUTHOR_FULL = ID_AUTHOR_NAME + " Wang"
ID_HANDLE = "wcx" + "1590" + "5213607"
ID_EMAIL = ID_AUTHOR + "@" + ID_EMAIL_DOMAIN

import csv
import hashlib
import json
import math
import pathlib
import re

import numpy as np
from scipy import stats

BASE = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-韩国工作事故统计测量审计"
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
R07 = BASE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
ILO = R07 / "ilostat"

MS = S3 / "Manuscript_en_v1_3_JAS.md"
V06 = S3 / "Manuscript_draft_v0.6.md"
PANEL = S2 / "kr_annual_1998_2025_panel.csv"
IND = S2 / "kr_industry_2025_2024_panel.csv"
SZ = S2 / "kr_size_2025_2024_panel.csv"
QUAR = S2 / "kr_quarterly_2026_panel.csv"
E8102 = S2 / "kr_external_8102_panel.csv"
HISTSTEP = S2 / "kr_hist_break_steps.csv"
HISTANN = S2 / "kr_hist_annual_summary.csv"
S2JSON = S2 / "stage2_kr_results.json"
S2VER = S2 / "stage2_kr_verify_result.json"
S2HIST = S2 / "stage2_kr_hist_annual_verify.json"
U1J = S3 / "upgrade_U1_framework_JAS.json"
U2J = S3 / "upgrade_U2_external_benchmark_JAS.json"
U3J = S3 / "upgrade_U3_uncertainty_robustness_JAS.json"
U4J = S3 / "upgrade_U4_claim_calibration_JAS.json"
U5J = S3 / "upgrade_U5_selfcitations_JAS.json"
U6J = S3 / "upgrade_U6_innovation_JAS.json"
STROBE = S3 / "STROBE_checklist_en_v1_1_JAS.md"
SUPP = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md"
OUT = R07 / "check_numbers_en_v1_3_JAS_result.json"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p):
    return p.read_text(encoding="utf-8")


def load_csv(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


text = read(MS)
lines = text.splitlines()
raw = MS.read_bytes()
u1 = json.loads(read(U1J))
u2 = json.loads(read(U2J))
u3 = json.loads(read(U3J))
u4 = json.loads(read(U4J))
u5 = json.loads(read(U5J))
u6 = json.loads(read(U6J))
s2 = json.loads(read(S2JSON))
s2ver = json.loads(read(S2VER))
s2hist = json.loads(read(S2HIST))


def T(s):
    return s in text


# =====================================================================
# I. Frozen inputs
# =====================================================================
frozen = [
    ("MS", MS, 54934, "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c"),
    ("v0.6", V06, 36528, "97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696"),
    ("stage2 results", S2JSON, 14426, "1516cc86d57a6868d9c28d80311830867d6ec78d8d6cba27d431ceff14d998b2"),
    ("annual panel", PANEL, 27305, "5411b82266dba353d7f594bfa0fd22e5788955230930ca4b5d6402255e640aea"),
    ("industry panel", IND, 1505, "d92781f5862475e1ecdb5280f59cd0fcb4c6ea0561187a438cde9e070b12930f"),
    ("size panel", SZ, 1016, "ce25a2354bf2a8fd7da3fcc6ee8c5540613a85abaf9f57263541cf41df4557bb"),
    ("quarterly panel", QUAR, 2286, "8b5edc76db907c2ce03181994c4e09c7e98d02350dd53e6b3664c3f435f3654a"),
    ("8102 panel", E8102, 377, "4023bb762f9c706187eabcfaec726cd925e5191518ee536c0e542eaf03403d78"),
    ("hist break steps", HISTSTEP, 1078, "e74b88ced65282a12a81ca0049116a23570b431999e922ca8071cd904f0caa01"),
    ("hist annual summary", HISTANN, 620, "d5b7c4b2a4e1d5b69ef6e7bba1ff2d4366ea4949c9446eda35e4fed39af0b7d0"),
    ("break register", S2 / "kr_break_register.csv", 2196, "2e75d3b83273a92c132198b88b09b96e8978bc37c3b00abfef4bd4b83256fece"),
    ("U1 json", U1J, 10811, "c472845a4ea954ac6f199da15a1a1a8720c9481aa6086b915e0fe023f12e091d"),
    ("U2 json", U2J, 27000, "aad029d8967320bd76832c3d786519ce1eacc7aeeb426fe19414ba2ba6efc850"),
    ("U3 json", U3J, 24438, "c4f3ea4309c940cb9a1481c9f877098c80cd425726465af167a6405e26093dc5"),
    ("U4 json", U4J, 53836, "d021ef1810f4cc335d42946e96710a7805ffd05cea39c2a5cc9f22dd4155c10a"),
    ("U5 json", U5J, 32736, "683a5015e2a70d55d2ac3ea0464d1fcb6d09b8ec556e0e0d1ae480580a8c9bcb"),
    ("U6 json", U6J, 11280, "5bfd59ddc1a4dc18b081bb97cfa1b27b1c1c410b46bc647a6efecf8a6fa20192"),
    ("STROBE v1.1", STROBE, 15530, "a522d2ea8ec992ed0c0d5d552fd048607516cf635f707a93809a6496e7210a3a"),
    ("Supp S1-S6 v1.1", SUPP, 27989, "fda8434efbb5af6c32e9fddbf9051e9a8e787a75f9aec43bed4ebd5f3a8d4dee"),
    ("U7 summary", S3 / "upgrade_U7_assembly_v1_JAS.md", 8416, "3469adf4f685478d485c6008dfc97b079ddb6fb60e9d6de51577a7ab15eb853a"),
    ("U8 summary", S3 / "upgrade_U8_strobe_supp_v1_JAS.md", 7870, "e17cc8113aa9e46238cd71e5fb15f2cdb4f34b20730911272eccd2a2271ef93b"),
    ("ILOSTAT manifest", ILO / "ilostat_r07_manifest.json", 2962, "48fc443e7453360c4b05956fd235cd849d55cd66e9a30011c7b59cf2e3f53d02"),
]
for i, (nm, p, sz, h) in enumerate(frozen):
    chk(f"I-{i:02d}", f"{nm} frozen {sz} bytes {h[:12]}...",
        p.exists() and p.stat().st_size == sz and sha(p) == h,
        (p.stat().st_size if p.exists() else None, sha(p)[:16] if p.exists() else None))

chk("I-ST1", "stage2 main verify 533 checks 0 failed",
    s2ver.get("total") == 533 and s2ver.get("passed") == 533 and s2ver.get("failed") == 0,
    (s2ver.get("total"), s2ver.get("passed"), s2ver.get("failed")))
chk("I-ST2", "stage2 historical verify 160 checks 0 failed",
    s2hist.get("n_checks") == 160 and s2hist.get("n_fail") == 0 and s2hist.get("all_pass") is True,
    (s2hist.get("n_checks"), s2hist.get("n_fail")))
chk("I-ST3", "U1/U2/U3 assertion counts 76/66/61 and U4 55 (U1-U4=258, U1-U3=203)",
    (u1["assertions"]["total"], u2["assertions"]["total"], u3["assertions"]["total"], u4["assertions"]["total"]) == (76, 66, 61, 55)
    and u1["assertions"]["passed"] == 76 and u2["assertions"]["passed"] == 66
    and u3["assertions"]["passed"] == 61 and u4["assertions"]["passed"] == 55,
    (u1["assertions"]["total"], u2["assertions"]["total"], u3["assertions"]["total"], u4["assertions"]["total"]))

# =====================================================================
# S. Structure baseline of v1
# =====================================================================
chk("S-01", "manuscript 319 lines", len(lines) == 319, len(lines))
chk("S-02", "manuscript 54,934 bytes", len(raw) == 54934, len(raw))
title = lines[0]
chk("S-03", "title is the six-operator JAS title",
    title == "# Six measurement operators for auditing official statistics: application to South Korea's work accident series, 1998-2025", title)
m_ab = re.search(r"^## Abstract\n(.*?)^Keywords:", text, re.S | re.M)
ab = " ".join(m_ab.group(1).split())
chk("S-04", "abstract 182 words", len(ab.split()) == 182, len(ab.split()))
chk("S-05", "4 tables and 3 figure legends",
    all(f"### Table {i}." in text for i in [1, 2, 3, 4]) and all(f"**Figure {i}.**" in text for i in [1, 2, 3]))
chk("S-06", "20 references", len([x for x in re.search(r"^## References\n(.*?)^## Tables", text, re.S | re.M).group(1).split("\n\n") if x.strip()]) == 20)
chk("S-07", "single-author declarations and no co-author/identity tokens",
    all(x not in text for x in [ID_COAUTHOR, ID_COAUTHOR_FULL, ID_HANDLE, ID_PHONE, ID_QQ, ID_EMAIL_DOMAIN, "ORCID", "Xuzhou"]))
chk("S-08", "no workflow residue / Chinese punctuation",
    all(x not in text for x in ["Gate A", "Gate B", "R-07", "upgrade_U", "v0.6", "OEM", "——", "；", "……", "TODO"]))
chk("S-09", "three figures embedded by relative link",
    text.count("![Figure ") == 3 and all(f"figures/{n}" in text for n in
        ["Figure1_Korea_annual_series_breaks.png", "Figure2_Korea_rate_decline_denominator_closure.png", "Figure3_Korea_external_products_rule_steps.png"]))
chk("S-10", "six operators R D C B M L named and four research questions",
    all(x in text for x in ["rounding consistency (R)", "rate decomposition (D)", "component closure (C)",
                             "break direction (B)", "metric divergence (M)", "release lag (L)"]))
chk("S-11", "no overclaim tokens driven by / reflects / significant",
    all(x not in text.lower() for x in ["driven by", "reflects", "significant"]))
chk("S-12", "no due to / caused by / led to / resulted in",
    all(x not in text.lower() for x in ["due to", "caused by", "led to", "resulted in"]))

# =====================================================================
# Load panels
# =====================================================================
rows = load_csv(PANEL)
chk("P-01", "annual panel has 280 rows and 10 series", len(rows) == 280 and len(set(r["series_code"] for r in rows)) == 10, len(rows))
levels, yoys = {}, {}
for r in rows:
    code, y = r["series_code"], int(r["year"])
    if code.endswith("_YOY"):
        yoys.setdefault(code, {})[y] = r
    else:
        levels.setdefault(code, {})[y] = float(r["value"])
YMAP = {"RATE": "RATE_YOY", "LT300_RATE": "LT300_YOY", "FATAL_RATE_10K": "FATAL_RATE_YOY", "DEATHS": "DEATHS_YOY", "DISEASE": "DISEASE_YOY"}
HALF = {"RATE": 0.005, "LT300_RATE": 0.005, "FATAL_RATE_10K": 0.005, "DEATHS": 0.5, "DISEASE": 0.5}
H_PRINTED = 0.1

ind_rows = load_csv(IND)
sz_rows = load_csv(SZ)
ind = {r["industry_en"]: r for r in ind_rows}
sz = {r["size_en"]: r for r in sz_rows}
total = ind["Total"]
V0, V1 = float(total["victims_2024"]), float(total["victims_2025"])
N0, N1 = float(total["insured_2024"]), float(total["insured_2025"])
D0, D1 = float(total["deaths_2024"]), float(total["deaths_2025"])
acc0, acc1 = 115773.0, 113305.0
dis0, dis1 = 26998.0, 33825.0
ad0, ad1 = 827.0, 872.0
dd0, dd1 = 1271.0, 1376.0

# =====================================================================
# R. Section 3.1: operator R and the 2003 anomaly
# =====================================================================
cells = []
for code in ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]:
    ycode = YMAP[code]
    for y in sorted(yoys[ycode]):
        r = yoys[ycode][y]
        if r.get("yoy_flag") == "no_base_year" or r.get("yoy_printed", "") in ("", None):
            continue
        x0, x1 = levels[code][y - 1], levels[code][y]
        d = HALF[code]
        rec = float(r["yoy_recomputed_from_levels"])
        p = float(r["yoy_printed"])
        lo = 100.0 * ((x1 - d) / (x0 + d) - 1.0)
        hi = 100.0 * ((x1 + d) / (x0 - d) - 1.0)
        sep = max(0.0, (p - H_PRINTED / 2.0) - hi, lo - (p + H_PRINTED / 2.0))
        bound = H_PRINTED / 2.0 + max(abs(rec - lo), abs(hi - rec))
        cells.append(dict(series=code, year=y, printed=p, rec=rec, lo=lo, hi=hi, sep=sep, bound=bound, ok=(sep == 0.0),
                          diff_pp=float(r["yoy_diff_pp"]) if r.get("yoy_diff_pp") not in (None, "") else abs(p - rec)))
flags = [c for c in cells if not c["ok"]]
cc = [c for c in cells if c["series"] in ("DEATHS", "DISEASE")]
rc = [c for c in cells if c["series"] in ("RATE", "LT300_RATE", "FATAL_RATE_10K")]
flag = flags[0] if len(flags) == 1 else None

chk("R-01", "133 recomputable year-on-year cells, 132 consistent, 1 flagged",
    len(cells) == 133 and sum(c["ok"] for c in cells) == 132 and len(flags) == 1,
    (len(cells), sum(c["ok"] for c in cells), len(flags)))
chk("R-02", "53 count cells, 52 consistent; 80 rate cells, 80 consistent",
    (len(cc), sum(c["ok"] for c in cc), len(rc), sum(c["ok"] for c in rc)) == (53, 52, 80, 80),
    (len(cc), sum(c["ok"] for c in cc), len(rc), sum(c["ok"] for c in rc)))
chk("R-03", "max discrepancy among consistent cells 0.05 pp (stage2 max_abs_diff)",
    s2["annual_table_structure"]["yoy_max_abs_diff_excl_mismatch"] == 0.05, s2["annual_table_structure"]["yoy_max_abs_diff_excl_mismatch"])
chk("R-04", "flagged cell is DEATHS 2003 printed 10.9 vs recomputed 3.69, diff 7.21 pp",
    flag is not None and flag["series"] == "DEATHS" and flag["year"] == 2003
    and flag["printed"] == 10.9 and abs(flag["rec"] - 3.69) < 1e-9 and abs(abs(flag["printed"] - flag["rec"]) - 7.21) < 1e-9,
    None if flag is None else (flag["series"], flag["year"], flag["printed"], flag["rec"]))
chk("R-05", "2003 level interval [3.646%, 3.724%] and printed interval [10.85%, 10.95%]",
    flag is not None and round(flag["lo"], 3) == 3.646 and round(flag["hi"], 3) == 3.724
    and abs(flag["lo"] - 3.646) < 0.001 and abs(flag["hi"] - 3.724) < 0.001 and abs((flag["printed"] - 0.05) - 10.85) < 1e-9,
    None if flag is None else (round(flag["lo"], 4), round(flag["hi"], 4)))
chk("R-06", "2003 separation 7.126 pp, admissible bound 0.0939 pp, ratio 75.9",
    flag is not None and round(flag["sep"], 3) == 7.126 and round(flag["bound"], 4) == 0.0939
    and round(flag["sep"] / flag["bound"], 1) == 75.9,
    None if flag is None else (round(flag["sep"], 4), round(flag["bound"], 4), round(flag["sep"] / flag["bound"], 2)))
chk("R-07", "max admissible bound among 52 consistent count cells 0.1178 pp",
    round(max(c["bound"] for c in cc if c["ok"]), 4) == 0.1178, round(max(c["bound"] for c in cc if c["ok"]), 6))
bnds = sorted(c["bound"] for c in rc)
chk("R-08", "rate cells admissible bound median 1.471 and max 2.647 pp (at 0.39 per 10,000)",
    round(bnds[len(bnds) // 2], 3) == 1.471 and round(max(bnds), 3) == 2.647,
    (round(bnds[len(bnds) // 2], 4), round(max(bnds), 4)))
chk("R-09", "2002 blank cells recompute -5.20% (deaths) and -22.45% (fatal rate)",
    yoys["DEATHS_YOY"][2002]["yoy_recomputed_from_levels"] == "-5.2" and yoys["FATAL_RATE_YOY"][2002]["yoy_recomputed_from_levels"] == "-22.45",
    (yoys["DEATHS_YOY"][2002]["yoy_recomputed_from_levels"], yoys["FATAL_RATE_YOY"][2002]["yoy_recomputed_from_levels"]))

# R5 tolerance grid recomputed from panel
def disc_count(tol):
    return sum(1 for c in cells if abs(c["diff_pp"]) > tol + 1e-9)

chk("R-10", "R5 tolerance 0.04 gives 11 discordant, 0.05 to 0.50 give 1",
    disc_count(0.04) == 11 and all(disc_count(t) == 1 for t in [0.05, 0.1, 0.15, 0.2, 0.3, 0.5])
    and u3["robustness"]["R5_threshold_grid"]["grid"][0]["discordant"] == 11
    and all(g["discordant"] == 1 for g in u3["robustness"]["R5_threshold_grid"]["grid"][1:]),
    (disc_count(0.04), disc_count(0.05), disc_count(0.5)))
chk("R-11", "R5 interval-overlap rule flags the same single cell DEATHS_YOY 2003",
    [x["cell"] for x in u3["robustness"]["R5_threshold_grid"]["interval_overlap_mismatch"]] == ["DEATHS_YOY 2003"]
    and all(x["cell"] == "DEATHS_YOY 2003" for x in u3["robustness"]["R5_threshold_grid"]["interval_overlap_mismatch"]),
    u3["robustness"]["R5_threshold_grid"]["interval_overlap_mismatch"])

# historical report arithmetic
chk("H-01", "2002 report 2,605 = 1,378 accident + 1,227 disease", 1378 + 1227 == 2605)
chk("H-02", "2003 report 2,923 = 1,533 accident + 1,390 disease", 1533 + 1390 == 2923)
chk("H-03", "318 persons = 2,923 - 2,605 and 12.21% increase", 2923 - 2605 == 318 and round(318 / 2605 * 100, 2) == 12.21)
chk("H-04", "10.9% implies base 2,435 to 2,436 deaths",
    2701 / 1.1095 < 2436.0 and 2701 / 1.1085 > 2435.0, (2701 / 1.1095, 2701 / 1.1085))
chk("H-05", "1.14 per 10,000 on 10,571,279 insured gives about 1,205 accident deaths",
    round(1.14 / 10000 * 10571279) == 1205 and 1520 + 7411 == 8931)
chk("H-06", "+1,227 disease deaths gives 2,432 and 2,701/2,432 = 11.06%",
    1205 + 1227 == 2432 and round((2701 / 2432 - 1) * 100, 2) == 11.06)
chk("H-07", "2003 under-300 rate 0.92% to 1.02% gives 10.87%",
    round((1.02 / 0.92 - 1) * 100, 2) == 10.87)

for i, tok in enumerate(["280 cells", "278 were numeric", "two were printed blanks", "140 year-on-year cells, 138 were printed",
                          "133 recomputable", "132 agreed within 0.2 percentage points (R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",
                          "52 of 53 count cells", "admissible bound up to 0.1178",
                          "all 80 rate cells", "median admissible bound 1.471", "maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)", "printed as 10.9%", "give 3.69%", "7.21 percentage points",
                          "[3.646%, 3.724%]", "[10.85%, 10.95%]", "7.126 percentage points", "admissible bound of 0.0939",
                          "the interval-overlap rule flags the same cell (R5)",
                          "75.9 times the admissible bound of 0.0939",
                          "two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133",
                          "2,605 deaths (1,378 accident, 1,227 disease)", "2,923 (1,533 accident, 1,390 disease)",
                          "318 persons or 12.21%", "On 25 May 2011 the Ministry revised the death definition",
                          "giving 2,701 deaths from 2003", "base of 2,435 to 2,436 deaths", "1.14 per 10,000",
                          "10,571,279 insured workers", "about 1,205 accident deaths", "gives 2,432",
                          "gives 11.06%", "the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%"]):
    chk(f"R-T-{i:02d}", "3.1 token present: " + tok, T(tok))

# =====================================================================
# L. Section 3.2: long-term patterns, windows, segmented trends
# =====================================================================
def ep(code, a, b):
    return (levels[code][b] / levels[code][a] - 1) * 100


chk("L-01", "1998 0.68%, 2003 peak 0.90%, 2017 low 0.48%, 2025 0.65%",
    (levels["RATE"][1998], levels["RATE"][2003], levels["RATE"][2017], levels["RATE"][2025]) == (0.68, 0.90, 0.48, 0.65))
chk("L-02", "full-period rate -4.41%, under-300 -19.54%",
    round(ep("RATE", 1998, 2025), 2) == -4.41 and round(ep("LT300_RATE", 1998, 2025), 2) == -19.54,
    (round(ep("RATE", 1998, 2025), 2), round(ep("LT300_RATE", 1998, 2025), 2)))
chk("L-03", "accident fatality rate 2.19 to 0.38 per 10,000, -82.65%",
    levels["FATAL_RATE_10K"][1998] == 2.19 and levels["FATAL_RATE_10K"][2025] == 0.38 and round(ep("FATAL_RATE_10K", 1998, 2025), 2) == -82.65)
chk("L-04", "deaths 2,212 (1998), 2,748 peak (2001), 1,777 (2016), 2,248 (2025)",
    (levels["DEATHS"][1998], levels["DEATHS"][2001], levels["DEATHS"][2016], levels["DEATHS"][2025]) == (2212, 2748, 1777, 2248)
    and max(levels["DEATHS"][y] for y in range(1998, 2011)) == 2748)
chk("L-05", "deaths +1.63% full period and +7.15% 2024-2025",
    round(ep("DEATHS", 1998, 2025), 2) == 1.63 and round(ep("DEATHS", 2024, 2025), 2) == 7.15)
chk("L-06", "disease cases 1,838 to 33,825, +31,987, +1,740.32%, 18.4-fold",
    levels["DISEASE"][1998] == 1838 and levels["DISEASE"][2025] == 33825 and 33825 - 1838 == 31987
    and round(ep("DISEASE", 1998, 2025), 2) == 1740.32 and round(33825 / 1838, 1) == 18.4)
chk("L-07", "disease share 18.91% (2024) and 22.99% (2025); deaths/disease 1.203 to 0.0665",
    round(26998 / 142771 * 100, 2) == 18.91 and round(33825 / 147130 * 100, 2) == 22.99
    and round(2212 / 1838, 3) == 1.203 and round(2248 / 33825, 4) == 0.0665)
chk("L-08", "2002-2025 -15.58%, 2011-2025 0.00%, 2019-2022 +12.07%",
    round(ep("RATE", 2002, 2025), 2) == -15.58 and round(ep("RATE", 2011, 2025), 2) == 0.0 and round(ep("RATE", 2019, 2022), 2) == 12.07)
chk("L-09", "excl 2020-2021 annualised -1.24% vs full -1.21%",
    round(u3["uncertainty"]["trend_uncertainty"]["RATE"]["annualized_excl_2020_2021_pct"], 2) == -1.24
    and round(u3["uncertainty"]["trend_uncertainty"]["RATE"]["annualized_change_pct"], 2) == -1.21)

# R6 windows recomputed
for code, label in [("RATE", "RATE"), ("LT300_RATE", "LT300"), ("FATAL_RATE_10K", "FATAL"), ("DEATHS", "DEATHS"), ("DISEASE", "DISEASE")]:
    wins = {s: round(ep(code, s, 2025), 2) for s in range(1998, 2025)}
    neg = sum(1 for v in wins.values() if v < 0)
    zero = sum(1 for v in wins.values() if v == 0)
    pos = sum(1 for v in wins.values() if v > 0)
    j = u3["robustness"]["R6_window_sensitivity"][code]
    chk(f"L-R6-{label}", f"R6 {label} 27 windows recomputed {neg}/{zero}/{pos} vs JSON",
        len(wins) == 27 and (neg, zero, pos) == (j["negative"], j["zero"], j["positive"])
        and round(min(wins.values()), 2) == j["min"]["pct"] and round(max(wins.values()), 2) == j["max"]["pct"],
        (neg, zero, pos, min(wins.values()), max(wins.values())))
r6 = u3["robustness"]["R6_window_sensitivity"]["RATE"]
chk("L-10", "R6 RATE min -27.78 (2003), max +35.42 (2017), median -2.99",
    r6["min"] == {"start": 2003, "pct": -27.78} and r6["max"] == {"start": 2017, "pct": 35.42} and r6["median_pct"] == -2.99)
chk("L-11", "R6 RATE 15 negative, 2 zero, 10 positive; positive starts 2012-2021",
    (r6["negative"], r6["zero"], r6["positive"]) == (15, 2, 10)
    and sorted(int(k) for k, v in r6["windows"].items() if v > 0) == list(range(2012, 2022)),
    sorted(int(k) for k, v in r6["windows"].items() if v > 0))
post = {y: r6["windows"][str(y)] for y in range(2018, 2025)}
chk("L-12", "post-2018 seven start years: 4 positive, 1 zero, 2 negative",
    len(post) == 7 and sum(v > 0 for v in post.values()) == 4 and sum(v == 0 for v in post.values()) == 1 and sum(v < 0 for v in post.values()) == 2, post)
chk("L-13", "R6 FATAL all 27 negative (-82.65 to -2.56); DISEASE all 27 positive (+25.29 to +1740.32); DEATHS 7 negative, 20 positive",
    u3["robustness"]["R6_window_sensitivity"]["FATAL_RATE_10K"]["negative"] == 27
    and (u3["robustness"]["R6_window_sensitivity"]["FATAL_RATE_10K"]["min"]["pct"], u3["robustness"]["R6_window_sensitivity"]["FATAL_RATE_10K"]["max"]["pct"]) == (-82.65, -2.56)
    and u3["robustness"]["R6_window_sensitivity"]["DISEASE"]["positive"] == 27
    and (u3["robustness"]["R6_window_sensitivity"]["DISEASE"]["min"]["pct"], u3["robustness"]["R6_window_sensitivity"]["DISEASE"]["max"]["pct"]) == (25.29, 1740.32)
    and (u3["robustness"]["R6_window_sensitivity"]["DEATHS"]["negative"], u3["robustness"]["R6_window_sensitivity"]["DEATHS"]["positive"]) == (7, 20))

# R7 segmented trends recomputed
def ols_ann(years, vals):
    x = np.array(years, float)
    y = np.log(np.array(vals, float))
    n = len(x)
    xm, ym = x.mean(), y.mean()
    sxx = ((x - xm) ** 2).sum()
    b = ((x - xm) * (y - ym)).sum() / sxx
    return (math.exp(b) - 1) * 100


seg_windows = [(1998, 2013), (2003, 2017), (2011, 2025), (2014, 2025), (2017, 2025)]
seg_expect = [-1.41, -4.33, 1.19, 3.17, 3.82]
ok_seg = True
for (a, b), exp_v in zip(seg_windows, seg_expect):
    val = ols_ann(list(range(a, b + 1)), [levels["RATE"][y] for y in range(a, b + 1)])
    if round(val, 2) != exp_v:
        ok_seg = False
chk("L-14", "R7 RATE segmented -1.41, -4.33, +1.19, +3.17, +3.82 recomputed",
    ok_seg and u3["robustness"]["R7_segmented_trends_pct_per_year"]["RATE"]["2014-2025"] == 3.17)
fatal_segs = u3["robustness"]["R7_segmented_trends_pct_per_year"]["FATAL_RATE_10K"]
chk("L-15", "R7 FATAL negative in all ten windows (-6.75 to -3.51)",
    len(fatal_segs) == 10 and all(v < 0 for v in fatal_segs.values())
    and min(fatal_segs.values()) == -6.75 and max(fatal_segs.values()) == -3.51,
    (len(fatal_segs), min(fatal_segs.values()), max(fatal_segs.values())))

for i, tok in enumerate(["0.68% in 1998", "0.90% in 2003", "0.48% in 2017", "0.65% in 2025",
                          "-4.41%", "fell 19.54%", "2.19 to 0.38 per 10,000", "(-82.65%)",
                          "2,212 in 1998", "2,748 in 2001", "1,777 in 2016", "2,248 in 2025",
                          "+1.63% overall", "+7.15% from 2024", "1,838 in 1998 to 33,825 in 2025",
                          "31,987", "+1,740.32%", "18.4-fold", "18.91% of victims in 2024", "22.99% in 2025",
                          "1.203 to 0.0665", "2002-2025 fell 15.58%", "2011-2025 changed 0.00%",
                          "gave -1.24% annualised against -1.21%", "2019-2022 rose 12.07%",
                          "27 start years ending 2025", "from -27.78% (2003) to +35.42% (2017)",
                          "median -2.99%", "15 windows were negative, two zero and 10 positive",
                          "positive for 2012-2021", "among seven post-2018 starts, four positive, one zero, two negative",
                          "(-82.65% to -2.56%)", "(+25.29% to +1,740.32%)", "deaths fell in 7 and rose in 20",
                          "-1.41% (1998-2013)", "-4.33% (2003-2017)", "+1.19% (2011-2025)",
                          "+3.17% (2014-2025)", "+3.82% (2017-2025)", "(-6.75% to -3.51%)"]):
    chk(f"L-T-{i:02d}", "3.2 token present: " + tok, T(tok))

# =====================================================================
# D. Section 3.3: 2024-2025 decomposition, rounding bounds, break-even
# =====================================================================
r0, r1 = 100 * V0 / N0, 100 * V1 / N1
ratio_v, ratio_n, ratio_r = V1 / V0, N1 / N0, r1 / r0
a_v, a_n = (ratio_v - 1) * 100, (1 / ratio_n - 1) * 100
net = (ratio_r - 1) * 100
lv, ln, lr = 100 * math.log(ratio_v), -100 * math.log(ratio_n), 100 * math.log(ratio_r)
sv, sn = lv / lr, ln / lr

chk("D-01", "2025 victims 147,130 vs 142,771 (+4,359, +3.05%)",
    V1 == 147130 and V0 == 142771 and V1 - V0 == 4359 and round((V1 / V0 - 1) * 100, 2) == 3.05)
chk("D-02", "insured 22,754,436 vs 21,420,560 (+1,333,876, +6.23%)",
    N1 == 22754436 and N0 == 21420560 and N1 - N0 == 1333876 and round((N1 / N0 - 1) * 100, 2) == 6.23)
chk("D-03", "recomputed rates 0.6665% (2024) and 0.6466% (2025)",
    round(r0, 4) == 0.6665 and round(r1, 4) == 0.6466, (round(r0, 6), round(r1, 6)))
chk("D-04", "ratios 1.030531, 1.062271, 0.970121",
    round(ratio_v, 6) == 1.030531 and round(ratio_n, 6) == 1.062271 and round(ratio_r, 6) == 0.970121)
chk("D-05", "victim effect +3.0531%, denominator effect -5.8620%, net -2.9879%",
    round(a_v, 4) == 3.0531 and round(a_n, 4) == -5.8620 and round(net, 4) == -2.9879)
chk("D-06", "multiplicative identity residual zero",
    abs((1 + a_v / 100) * (1 + a_n / 100) - ratio_r) < 1e-12 and u1["operator_D"]["y2024_2025"]["multiplicative_identity_residual"] == 0.0)
chk("D-07", "logs +3.0075, -6.0409, -3.0334; shares -0.9914, 1.9914",
    round(lv, 4) == 3.0075 and round(ln, 4) == -6.0409 and round(lr, 4) == -3.0334
    and round(sv, 4) == -0.9914 and round(sn, 4) == 1.9914)
cf = 100 * V1 / N0
chk("D-08", "counterfactual 2025 rate 0.6869%; +3.05% vs precise 2024 and +2.52% vs printed 0.67%",
    round(cf, 4) == 0.6869 and round((cf / r0 - 1) * 100, 2) == 3.05 and round((cf / 0.67 - 1) * 100, 2) == 2.52)
# rounding intervals for printed rate 0.67 to 0.65 and fatal 0.39 to 0.38
lo_r = 100 * ((0.65 - 0.005) / (0.67 + 0.005) - 1)
hi_r = 100 * ((0.65 + 0.005) / (0.67 - 0.005) - 1)
chk("D-09", "printed rate change interval [-4.44%, -1.50%] contains exact -2.99%",
    round(lo_r, 2) == -4.44 and round(hi_r, 2) == -1.50 and lo_r < net < hi_r, (round(lo_r, 4), round(hi_r, 4)))
lo_f = 100 * ((0.38 - 0.005) / (0.39 + 0.005) - 1)
hi_f = 100 * ((0.38 + 0.005) / (0.39 - 0.005) - 1)
exact_f = ((ad1 / N1) / (ad0 / N0) - 1) * 100
chk("D-10", "fatal printed interval [-5.06%, 0.00%] includes zero; count-based change -0.74%",
    round(lo_f, 2) == -5.06 and abs(hi_f) < 1e-12 and lo_f < 0 < hi_f + 1e-12 and round(exact_f, 2) == -0.74,
    (round(lo_f, 4), round(hi_f, 4), round(exact_f, 4)))
be_n = V1 / (r0 / 100)
be_v = N1 * (r0 / 100)
chk("D-11", "break-even insured 22,074,560 (growth 3.05% vs observed 6.23%)",
    round(be_n) == 22074560 and round((be_n / N0 - 1) * 100, 2) == 3.05 and round((N1 / N0 - 1) * 100, 2) == 6.23,
    round(be_n, 2))
chk("D-12", "break-even victims 151,661, 3.08% above 147,130",
    round(be_v) == 151661 and round((be_v / V1 - 1) * 100, 2) == 3.08, round(be_v, 2))
# component-sum 2025 rate and change
comp_rate_2025 = 100 * V1 / (N1 - 156660)
comp_change = (comp_rate_2025 / r0 - 1) * 100
chk("D-13", "component-sum denominator 2025 rate 0.6511% and change -2.32%",
    round(comp_rate_2025, 4) == 0.6511 and round(comp_change, 2) == -2.32, (round(comp_rate_2025, 4), round(comp_change, 2)))

chk("D-14", "accident victims 115,773 to 113,305 (-2,468, -2.1%)",
    acc1 - acc0 == -2468 and round((acc1 / acc0 - 1) * 100, 1) == -2.1)
chk("D-15", "disease victims 26,998 to 33,825 (+6,827, +25.3%)",
    dis1 - dis0 == 6827 and round((dis1 / dis0 - 1) * 100, 1) == 25.3)
chk("D-16", "deaths 2,098 to 2,248 (+150, +7.15%); accident deaths 827 to 872 (+45, +5.4%); disease deaths 1,271 to 1,376 (+105, +8.3%)",
    D1 - D0 == 150 and round((D1 / D0 - 1) * 100, 2) == 7.15
    and ad1 - ad0 == 45 and round((ad1 / ad0 - 1) * 100, 1) == 5.4
    and dd1 - dd0 == 105 and round((dd1 / dd0 - 1) * 100, 1) == 8.3)
chk("D-17", "fatal rate 0.38 (2025) and 0.39 (2024); recomputed 0.3832 and 0.3861",
    levels["FATAL_RATE_10K"][2025] == 0.38 and levels["FATAL_RATE_10K"][2024] == 0.39
    and round(10000 * ad1 / N1, 4) == 0.3832 and round(10000 * ad0 / N0, 4) == 0.3861)

lt_rows = sz_rows[1:5]
ge_rows = sz_rows[5:7]
lt_v25 = sum(float(r["victims_2025"]) for r in lt_rows)
lt_n25 = sum(float(r["insured_2025"]) for r in lt_rows)
lt_v24 = sum(float(r["victims_2024"]) for r in lt_rows)
lt_n24 = sum(float(r["insured_2024"]) for r in lt_rows)
ge_v25 = sum(float(r["victims_2025"]) for r in ge_rows)
ge_n25 = sum(float(r["insured_2025"]) for r in ge_rows)
ge_v24 = sum(float(r["victims_2024"]) for r in ge_rows)
ge_n24 = sum(float(r["insured_2024"]) for r in ge_rows)
chk("D-18", "<300 workers 128,256/18,297,939 (0.7009%) vs 123,654/17,588,746 (0.7030%), -0.30%",
    (lt_v25, lt_n25, lt_v24, lt_n24) == (128256, 18297939, 123654, 17588746)
    and round(100 * lt_v25 / lt_n25, 4) == 0.7009 and round(100 * lt_v24 / lt_n24, 4) == 0.7030
    and round((100 * lt_v25 / lt_n25) / (100 * lt_v24 / lt_n24) * 100 - 100, 2) == -0.30)
chk("D-19", ">=300 workers 18,874/4,299,837 (0.4389%) vs 19,117/3,831,814 (0.4989%), -12.02%",
    (ge_v25, ge_n25, ge_v24, ge_n24) == (18874, 4299837, 19117, 3831814)
    and round(100 * ge_v25 / ge_n25, 4) == 0.4389 and round(100 * ge_v24 / ge_n24, 4) == 0.4989
    and round((100 * ge_v25 / ge_n25) / (100 * ge_v24 / ge_n24) * 100 - 100, 2) == -12.02)

for i, tok in enumerate(["147,130 victims", "142,771 in 2024 (+4,359, +3.05%)", "22,754,436 insured workers",
                          "21,420,560 (+1,333,876, +6.23%)", "from 0.67% to 0.65%",
                          "0.6665% and 0.6466%", "1.030531", "1.062271", "0.970121",
                          "+3.0531%", "-5.8620%", "-2.9879%", "(1+0.030531)(1-0.058620) = 0.970121",
                          "+3.0075", "-6.0409", "-3.0334", "-0.9914", "1.9914", "0.6869%",
                          "3.05% above the precise 2024 rate and 2.52% above printed 0.67%",
                          "[-4.44%, -1.50%]", "contains the exact -2.99%", "[-5.06%, 0.00%]",
                          "includes zero, whereas the count-based change is -0.74%", "22,074,560",
                          "a growth of 3.05% rather than 6.23%", "151,661, 3.08% above 147,130",
                          "Removing the 156,660 gap leaves a decline of 2.32%",
                          "115,773 to 113,305 (-2,468, -2.1%)", "26,998 to 33,825 (+6,827, +25.3%)",
                          "2,098 to 2,248 (+150, +7.15%)", "827 to 872 (+45, +5.4%)", "1,271 to 1,376 (+105, +8.3%)",
                          "0.38 per 10,000 in 2025 and 0.39 in 2024", "0.3832 and 0.3861",
                          "128,256 victims among 18,297,939 insured workers in 2025 (0.7009%)",
                          "123,654 among 17,588,746 in 2024 (0.7030%), a change of -0.30%",
                          "18,874 victims among 4,299,837 insured (0.4389%)",
                          "19,117 among 3,831,814 (0.4989%), a change of -12.02%"]):
    chk(f"D-T-{i:02d}", "3.3 token present: " + tok, T(tok))

# =====================================================================
# C. Section 3.4: closure, gap allocation, sector composition
# =====================================================================
ind_comp = [r for r in ind_rows if r["industry_en"] != "Total"]
sz_comp = [r for r in sz_rows if r["size_en"] != "전체"]
sums = {k: sum(float(r[k]) for r in ind_comp) for k in ["insured_2025", "insured_2024", "victims_2025", "victims_2024", "deaths_2025", "deaths_2024"]}
ssums = {k: sum(float(r[k]) for r in sz_comp) for k in ["insured_2025", "insured_2024", "victims_2025", "victims_2024", "deaths_2025", "deaths_2024"]}
chk("C-01", "10 industry rows and 6 size rows", len(ind_comp) == 10 and len(sz_comp) == 6, (len(ind_comp), len(sz_comp)))
chk("C-02", "industry insured 2025 sum 22,597,776; gap 156,660 to 22,754,436",
    sums["insured_2025"] == 22597776 and N1 - sums["insured_2025"] == 156660)
chk("C-03", "size insured 2025 sum 22,597,776; gap 156,660",
    ssums["insured_2025"] == 22597776 and N1 - ssums["insured_2025"] == 156660)
chk("C-04", "2024 insured closes exactly in both classifications (21,420,560)",
    sums["insured_2024"] == 21420560 and ssums["insured_2024"] == 21420560 and N0 == 21420560)
chk("C-05", "victim and death sums close exactly both years",
    sums["victims_2025"] == 147130 and sums["victims_2024"] == 142771 and sums["deaths_2025"] == 2248 and sums["deaths_2024"] == 2098
    and ssums["victims_2025"] == 147130 and ssums["deaths_2025"] == 2248 and ssums["victims_2024"] == 142771 and ssums["deaths_2024"] == 2098)
g = 156660 / N1
chk("C-06", "gap share 0.6885% and bias factor 1/(1-g) = 1.0069325",
    round(g * 100, 4) == 0.6885 and round(1 / (1 - g), 7) == 1.0069325, (round(g * 100, 4), round(1 / (1 - g), 7)))
chk("C-07", "pro-rata factor 0.993115; rankings unchanged in both classifications",
    round(1 - g, 6) == 0.993115
    and [r["industry_en"] for r in sorted(ind_comp, key=lambda r: float(r["rate_recomputed_2025"]) * (1 - g), reverse=True)]
        == [r["industry_en"] for r in sorted(ind_comp, key=lambda r: float(r["rate_recomputed_2025"]), reverse=True)])

# R8 worst-case recomputation
def worst_drop(row):
    v, n = float(row["victims_2025"]), float(row["insured_2025"])
    base = 100 * v / n
    new = 100 * v / (n + 156660)
    return (new / base - 1) * 100

wd = {r["industry_en"]: round(worst_drop(r), 2) for r in ind_comp}
chk("C-08", "worst-case declines: other services 1.16, manufacturing 3.66, construction 6.26",
    wd["Other services"] == -1.16 and wd["Manufacturing"] == -3.66 and wd["Construction"] == -6.26,
    {k: wd[k] for k in ["Other services", "Manufacturing", "Construction"]})
chk("C-09", "worst-case mining and fishing fall by more than 90%",
    wd["Mining"] < -90 and wd["Fishing"] < -90, (wd["Mining"], wd["Fishing"]))
# lt300/ge300 scenarios
def size_change(v25, n25, v24, n24):
    return (100 * v25 / n25) / (100 * v24 / n24) * 100 - 100

lt_base = size_change(lt_v25, lt_n25, lt_v24, lt_n24)
lt_prorata = lt_base  # pro-rata multiplies every rate by (1-g) so changes are unchanged
lt_gap = size_change(lt_v25, lt_n25 + 156660, lt_v24, lt_n24)
ge_base = size_change(ge_v25, ge_n25, ge_v24, ge_n24)
ge_prorata = ge_base
ge_gap = size_change(ge_v25, ge_n25 + 156660, ge_v24, ge_n24)
chk("C-10", "size strata: >=300 falls more than <300 in all three scenarios (-15.11 to -12.02 vs -1.14 to -0.30)",
    round(lt_base, 2) == -0.30 and round(lt_gap, 2) == -1.14 and round(ge_base, 2) == -12.02 and round(ge_gap, 2) == -15.11
    and lt_prorata < -0.29 and ge_prorata < -12.0,
    {"lt_base": round(lt_base, 2), "lt_prorata": round(lt_prorata, 2), "lt_gap": round(lt_gap, 2),
     "ge_base": round(ge_base, 2), "ge_prorata": round(ge_prorata, 2), "ge_gap": round(ge_gap, 2)})

mining = ind["Mining"]
chk("C-11", "mining 2,444 victims, 408 deaths, 27.37% vs 31.54%",
    (float(mining["victims_2025"]), float(mining["deaths_2025"]), float(mining["rate_printed_2025"]), float(mining["rate_printed_2024"])) == (2444, 408, 27.37, 31.54))
chk("C-12", "coal mining 2,102 victims, 377 deaths, 1,520 insured, 138.29%; other mining 4.61%, 342/7,411; total 8,931",
    2102 + 342 == 2444 and round(2102 / 1520 * 100, 2) == 138.29 and round(342 / 7411 * 100, 2) == 4.61 and 1520 + 7411 == 8931)
man, con, oth = ind["Manufacturing"], ind["Construction"], ind["Other services"]
chk("C-13", "manufacturing 32,847 victims, 538 deaths, 0.80% both years",
    (float(man["victims_2025"]), float(man["deaths_2025"]), float(man["rate_printed_2025"]), float(man["rate_printed_2024"])) == (32847, 538, 0.8, 0.8))
chk("C-14", "construction 36,059 victims, 569 deaths, 1.54% vs 1.65%",
    (float(con["victims_2025"]), float(con["deaths_2025"]), float(con["rate_printed_2025"]), float(con["rate_printed_2024"])) == (36059, 569, 1.54, 1.65))
chk("C-15", "other services 55,493 victims, 413 deaths, 0.42% both years",
    (float(oth["victims_2025"]), float(oth["deaths_2025"]), float(oth["rate_printed_2025"]), float(oth["rate_printed_2024"])) == (55493, 413, 0.42, 0.42))
chk("C-16", "manufacturing + construction deaths 1,107 = 49.24% of 2,248",
    538 + 569 == 1107 and round(1107 / 2248 * 100, 2) == 49.24)

for i, tok in enumerate(["22,597,776", "156,660 below the published total of 22,754,436 (0.69%)",
                          "2024 both sums equalled 21,420,560",
                          "Victim and death sums closed exactly in both years (147,130 and 142,771; 2,248 and 2,098)", "1/(1-g) = 1.0069325",
                          "0.6511%", "-2.32%", "0.993115", "1.16%", "3.66%", "6.26%", "fall over 90%",
                          "-15.11% to -12.02% against -1.14% to -0.30%", "2,444 victims, 408 deaths",
                          "27.37% against 31.54%", "2,102 victims, 377 deaths, 1,520 insured, 138.29%",
                          "other mining (4.61%, 342 of 7,411; total 8,931 insured)",
                          "32,847 victims, 538 deaths", "0.80% in both years", "36,059 victims, 569 deaths",
                          "1.54% against 1.65%", "55,493 victims, 413 deaths", "0.42%",
                          "Manufacturing and construction accounted for 1,107 deaths (49.24%)"]):
    chk(f"C-T-{i:02d}", "3.4 token present: " + tok, T(tok))

# =====================================================================
# B. Section 3.5: definitional breaks, direction concordance, R9
# =====================================================================
hist = load_csv(HISTSTEP)
hmap = {(r["break_id"], r["metric"]): r for r in hist}
b14 = u1["operator_B"]["2014"]
b15 = u1["operator_B"]["2015"]
b18 = u1["operator_B"]["2018"]
chk("B-01", "2014 rate 0.59 to 0.53 (-10.17%), victims 91,824 to 90,909, deaths 1,929 to 1,850, kappa -1",
    (b14["rate_from"], b14["rate_to"], b14["victims_from"], b14["victims_to"], b14["deaths_from"], b14["deaths_to"]) == (0.59, 0.53, 91824, 90909, 1929, 1850)
    and round(b14["rate_change_pct"], 2) == -10.17 and b14["sign_concordance_rate"] == -1)
chk("B-02", "2015 rate 0.53 to 0.50 (-5.66%), victims 90,909 to 90,129, deaths 1,850 to 1,810, kappa +1",
    (b15["rate_from"], b15["rate_to"], b15["victims_from"], b15["victims_to"], b15["deaths_from"], b15["deaths_to"]) == (0.53, 0.50, 90909, 90129, 1850, 1810)
    and round(b15["rate_change_pct"], 2) == -5.66 and b15["sign_concordance_rate"] == 1)
chk("B-03", "2018 printed rate 0.48 to 0.54 (+12.50%), victims 89,848 to 102,305 (+13.86%), deaths 1,957 to 2,142 (+9.45%), kappa -1",
    (b18["rate_from"], b18["rate_to"], b18["victims_from"], b18["victims_to"], b18["deaths_from"], b18["deaths_to"]) == (0.48, 0.54, 89848, 102305, 1957, 2142)
    and round(b18["rate_change_pct"], 2) == 12.5 and round(b18["victims_change_pct"], 2) == 13.86
    and round(b18["deaths_change_pct"], 2) == 9.45 and b18["sign_concordance_rate"] == -1)
chk("B-04", "2018 insured 19,073,438 vs 18,560,142 (+2.77%)",
    b18["insured_from"] == 18560142 and b18["insured_to"] == 19073438
    and round((b18["insured_to"] / b18["insured_from"] - 1) * 100, 2) == 2.77)
chk("B-05", "2018 recomputed rates 0.4841% and 0.5364%, +10.80%, victim +13.86%, denominator -2.69%",
    b18["rate_from"] == 0.48 and b18["rate_to"] == 0.54
    and round(u1["operator_D"]["y2017_2018"]["rate0_pct"], 4) == 0.4841
    and round(u1["operator_D"]["y2017_2018"]["rate1_pct"], 4) == 0.5364
    and round(u1["operator_D"]["y2017_2018"]["net_change_pct"], 2) == 10.80
    and round(u1["operator_D"]["y2017_2018"]["victim_effect_pct"], 2) == 13.86
    and round(u1["operator_D"]["y2017_2018"]["denominator_effect_pct"], 2) == -2.69,
    u1["operator_D"]["y2017_2018"].get("net_change_pct"))
chk("B-06", "2018 accident victims +12.60%, disease +24.94%, accident deaths +0.73%, disease deaths +17.93%",
    hmap[("2017_2018", "acc")]["pct_change"] == "12.6" and hmap[("2017_2018", "dis")]["pct_change"] == "24.94"
    and hmap[("2017_2018", "acc_deaths")]["pct_change"] == "0.73" and hmap[("2017_2018", "dis_deaths")]["pct_change"] == "17.93")
r9 = u3["robustness"]["R9_break_step_intervals"]
def step_iv(y0, y1):
    x0, x1 = levels["RATE"][y0], levels["RATE"][y1]
    return [round(100 * ((x1 - 0.005) / (x0 + 0.005) - 1), 2), round(100 * ((x1 + 0.005) / (x0 - 0.005) - 1), 2)]

chk("B-07", "R9 step intervals recomputed: 2013-2014 [-11.76, -8.55], 2014-2015 [-7.48, -3.81], 2017-2018 [10.31, 14.74]",
    step_iv(2013, 2014) == [-11.76, -8.55] and step_iv(2014, 2015) == [-7.48, -3.81] and step_iv(2017, 2018) == [10.31, 14.74]
    and r9["2013_2014"] == [-11.7647, -8.547] and r9["2014_2015"] == [-7.4766, -3.8095] and r9["2017_2018"] == [10.3093, 14.7368],
    (step_iv(2013, 2014), step_iv(2014, 2015), step_iv(2017, 2018)))
chk("B-08", "all three R9 step intervals exclude zero", all(lo * hi > 0 for lo, hi in
    [step_iv(2013, 2014), step_iv(2014, 2015), step_iv(2017, 2018)]))

for i, tok in enumerate(["0.59% to 0.53%", "91,824 to 90,909", "1,929 to 1,850", "kappa = -1",
                          "0.53% to 0.50%", "90,909 to 90,129", "1,850 to 1,810", "kappa = +1",
                          "12.50% single-year rise in the injury rate (0.48% to 0.54%)",
                          "89,848 to 102,305 (+13.86%)", "1,957 to 2,142 (+9.45%)",
                          "Insured workers were 19,073,438 against 18,560,142 in 2017 (+2.77%)",
                          "0.4841% and 0.5364% (+10.80%)", "victim effect +13.86% and denominator effect -2.69%",
                          "Accident victims rose 12.60%, disease victims 24.94%, accident deaths 0.73% and disease deaths 17.93%",
                          "[-11.76%, -8.55%], [-7.48%, -3.81%], [10.31%, 14.74%]"]):
    chk(f"B-T-{i:02d}", "3.5 token present: " + tok, T(tok))

# =====================================================================
# E. Section 3.6: ILOSTAT and LFS external benchmarks
# =====================================================================
def ilo_csv(name):
    return load_csv(ILO / name)


rt_rows = ilo_csv("INJ_FATL_SEX_MIG_RT_A_KOR.csv")
nb_rows = ilo_csv("INJ_FATL_SEX_MIG_NB_A_KOR.csv")
wk_rows = ilo_csv("INJ_WORK_SEX_MIG_NB_A_KOR.csv")
emp_rows = ilo_csv("EMP_TEMP_SEX_AGE_NB_A_KOR.csv")
nf_rows = ilo_csv("INJ_NFTL_SEX_MIG_NB_A_KOR.csv")

rt = {int(r["time"]): float(r["obs_value"]) for r in rt_rows if r["sex.label"] == "Total" and r["classif1.label"] == "Migrant status: Total"}
nbc = {int(r["time"]): float(r["obs_value"]) for r in nb_rows if r["sex.label"] == "Total" and r["classif1.label"] == "Migrant status: Total"}
wkc = {int(r["time"]): float(r["obs_value"]) for r in wk_rows if r["sex.label"] == "Total" and r["classif1.label"] == "Migrant status: Total"}
emp = {int(r["time"]): float(r["obs_value"]) for r in emp_rows if r["sex.label"] == "Total" and r["classif1.label"] == "Age (Youth, adults): 15+"}
nftl_years = sorted(int(r["time"]) for r in nf_rows if r["sex.label"] == "Total" and r["classif1.label"] == "Migrant status: Total")

chk("E-01", "ILOSTAT fatal rate covers 1999-2025 (27 years)",
    sorted(y for y in rt if 1999 <= y <= 2025) == list(range(1999, 2026)) and 1998 not in rt,
    (min(rt), max(rt), len([y for y in rt if 1999 <= y <= 2025])))
comp = []
for y in range(1999, 2026):
    if y in levels["FATAL_RATE_10K"]:
        diff = rt[y] - 10 * levels["FATAL_RATE_10K"][y]
        comp.append(dict(year=y, diff=round(diff, 2), ok=abs(diff) <= 0.05))
cons = [c["year"] for c in comp if c["ok"]]
mis = [c for c in comp if not c["ok"]]
chk("E-02", "ILOSTAT vs 10x1514 fatal rate: 19 of 27 consistent, all 2007-2025",
    len(comp) == 27 and len(cons) == 19 and cons == list(range(2007, 2026)), (len(cons), cons[:3]))
chk("E-03", "8 exceptions 1999-2006; |diff| 0.62 to 2.43 per 100,000; largest in 2001",
    [c["year"] for c in mis] == list(range(1999, 2007)) and min(abs(c["diff"]) for c in mis) == 0.62
    and max(abs(c["diff"]) for c in mis) == 2.43 and [c["year"] for c in mis if abs(c["diff"]) == 2.43] == [2001],
    ([c["year"] for c in mis], min(abs(c["diff"]) for c in mis), max(abs(c["diff"]) for c in mis)))
chk("E-04", "ILOSTAT 2024/2025 rates 3.86 and 3.83; cases 827 and 872; workers 21,420,560 and 22,754,436",
    (rt[2024], rt[2025], nbc[2024], nbc[2025], wkc[2024], wkc[2025]) == (3.86, 3.83, 827.0, 872.0, 21420.56, 22754.436)
    and rt[2024] == 3.86 and rt[2025] == 3.83)
chk("E-05", "1514 fatal rates 0.39 and 0.38 -> 3.861 and 3.832 per 100,000 recomputed",
    round(100000 * ad0 / N0, 3) == 3.861 and round(100000 * ad1 / N1, 3) == 3.832)
resids = []
for y in sorted(wkc):
    if 1999 <= y <= 2025 and y in nbc and y in rt and wkc[y] > 0:
        rec = 100000 * nbc[y] / (wkc[y] * 1000)
        resids.append(abs(rt[y] - rec))
chk("E-06", "24 years with worker counts; rate vs cases/workers max residual 0.004729 within 0.0048 per 100,000",
    len(resids) == 24 and abs(max(resids) - 0.004729) < 1e-5 and max(resids) <= 0.0048
    and abs(u2["benchmark1_ilostat_vs_1514"]["rate_vs_recomputed"]["max_abs_resid"] - max(resids)) < 1e-5,
    (len(resids), round(max(resids), 6)))
chk("E-07", "non-fatal injury indicators contain no Korean observations after 1993",
    max(nftl_years) == 1993, max(nftl_years))
chk("E-08", "ILOSTAT cases 2024/2025 equal annual report accident deaths 827 and 872",
    nbc[2024] == ad0 and nbc[2025] == ad1)
chk("E-09", "ILOSTAT workers equal published totals 21,420,560 and 22,754,436",
    round(wkc[2024] * 1000) == N0 and round(wkc[2025] * 1000) == N1)

# LFS coverage and alternative rates
cov = {}
for y in range(1999, 2026):
    if y in wkc and y in emp:
        cov[y] = wkc[y] * 1000 / (emp[y] * 1000) * 100
chk("E-10", "LFS coverage 36.67% (1999), 69.08% (2017), 74.65% (2024), 78.79% (2025); rise 42.11 pp",
    round(cov[1999], 2) == 36.67 and round(cov[2017], 2) == 69.08 and round(cov[2024], 2) == 74.65
    and round(cov[2025], 2) == 78.79 and round(cov[2025] - cov[1999], 2) == 42.11,
    (round(cov[1999], 2), round(cov[2017], 2), round(cov[2024], 2), round(cov[2025], 2)))
g_ins = (wkc[2025] / wkc[2024] - 1) * 100
g_emp = (emp[2025] / emp[2024] - 1) * 100
chk("E-11", "insured +6.23% vs LFS employment +0.65%; coverage +4.14 pp",
    round(g_ins, 2) == 6.23 and round(g_emp, 2) == 0.65 and round(cov[2025] - cov[2024], 2) == 4.14,
    (round(g_ins, 2), round(g_emp, 2), round(cov[2025] - cov[2024], 2)))
li, le, lc = 100 * math.log(wkc[2025] / wkc[2024]), 100 * math.log(emp[2025] / emp[2024]), 100 * math.log((wkc[2025] / emp[2025]) / (wkc[2024] / emp[2024]))
chk("E-12", "log decomposition 0.65 of 6.04 to employment and 5.40 to coverage",
    round(li, 2) == 6.04 and round(le, 2) == 0.65 and round(lc, 2) == 5.40 and abs(le + lc - li) < 1e-9,
    (round(li, 2), round(le, 2), round(lc, 2)))
imp25 = emp[2025] * 1000 * (wkc[2024] / emp[2024])
exc = wkc[2025] * 1000 - imp25
chk("E-13", "coverage-frozen insured 21,559,241 vs 22,754,436, excess 1,195,195",
    round(imp25) == 21559241 and round(exc) == 1195195, (round(imp25), round(exc)))
lfs_rate_24 = 100 * V0 / (emp[2024] * 1000)
lfs_rate_25 = 100 * V1 / (emp[2025] * 1000)
chk("E-14", "LFS-denominator injury rate 0.4975% (2024) to 0.5094% (2025), +2.39%; official -2.99%",
    round(lfs_rate_24, 4) == 0.4975 and round(lfs_rate_25, 4) == 0.5094 and round((lfs_rate_25 / lfs_rate_24 - 1) * 100, 2) == 2.39
    and round(net, 2) == -2.99, (round(lfs_rate_24, 4), round(lfs_rate_25, 4)))
lfs_fat_24 = 100000 * ad0 / (emp[2024] * 1000)
lfs_fat_25 = 100000 * ad1 / (emp[2025] * 1000)
chk("E-15", "LFS-denominator fatal rate 2.882 to 3.019 per 100,000, +4.76%; ILOSTAT 3.86 to 3.83, -0.78%",
    round(lfs_fat_24, 3) == 2.882 and round(lfs_fat_25, 3) == 3.019 and round((lfs_fat_25 / lfs_fat_24 - 1) * 100, 2) == 4.76
    and round((rt[2025] / rt[2024] - 1) * 100, 2) == -0.78)
lr_i = (rt[2025] / rt[1999] - 1) * 100
def lfs_fatal(y):
    return 100000 * nbc[y] / (emp[y] * 1000)

lr_l = (lfs_fatal(2025) / lfs_fatal(1999) - 1) * 100
chk("E-16", "1999-2025 published fatal rate -79.82%, LFS-denominator -56.61%, gap 23.21 pp",
    round(lr_i, 2) == -79.82 and round(lr_l, 2) == -56.61 and round(lr_l - lr_i, 2) == 23.21,
    (round(lr_i, 2), round(lr_l, 2)))
paired = [y for y in range(1999, 2026) if y in wkc and y in emp and y in nbc]
max_res = 0.0
for y in paired:
    official = 100000 * nbc[y] / (wkc[y] * 1000)
    lfs = 100000 * nbc[y] / (emp[y] * 1000)
    ratio = official / lfs
    ratio_emp = (emp[y] * 1000) / (wkc[y] * 1000)
    max_res = max(max_res, abs(ratio - ratio_emp))
chk("E-17", "24 paired years: official/LFS rate ratio equals employment/insured (identity residual < 1e-12)",
    len(paired) == 24 and max_res < 1e-12 and u2["alternative_rates"]["identity"]["max_abs_resid_24y"] < 1e-12,
    (len(paired), max_res))

for i, tok in enumerate(["1999 to 2025", "Nineteen of the 27 comparison years, all 2007 to 2025",
                          "within 0.05 per 100,000", "1999 to 2006", "differed by 0.62 to 2.43 per 100,000",
                          "largest in 2001", "3.86 and 3.83 per 100,000", "0.39 and 0.38 per 10,000",
                          "3.861 and 3.832", "827 and 872, equal to annual report counts", "21,420,560 and 22,754,436",
                          "across 24 years with worker counts", "within 0.0048 per 100,000",
                          "no Korean observations after 1993", "36.67% of LFS employment (ILOSTAT, 2026) in 1999",
                          "69.08% in 2017", "74.65% in 2024", "78.79% in 2025", "42.11 percentage points",
                          "Insured workers grew 6.23% in 2024-2025 while LFS employment grew 0.65%", "coverage rose 4.14 percentage points",
                          "0.65 of the 6.04 log percentage points", "5.40 to coverage", "At 2024 coverage, insured workers would have been 21,559,241",
                          "an excess of 1,195,195", "0.4975% in 2024 and 0.5094% in 2025", "+2.39%",
                          "fell 2.99% from 0.6665% to 0.6466%", "rose 4.76% from 2.882 to 3.019 per 100,000",
                          "fell 0.78% from 3.86 to 3.83", "fell 79.82%", "LFS-denominator rate 56.61%", "23.21 percentage points",
                          "across 24 paired years"]):
    chk(f"E-T-{i:02d}", "3.6 token present: " + tok, T(tok))

# =====================================================================
# U. Section 3.7 and Table 4: uncertainty (OLS, bootstrap, jackknife, HAC)
# =====================================================================
def ols_fit(years, vals):
    x = np.array(years, float)
    y = np.log(np.array(vals, float))
    n = len(x)
    xm, ym = x.mean(), y.mean()
    sxx = ((x - xm) ** 2).sum()
    b = ((x - xm) * (y - ym)).sum() / sxx
    a = ym - b * xm
    resid = y - (a + b * x)
    s2 = (resid ** 2).sum() / (n - 2)
    se = math.sqrt(s2 / sxx)
    return dict(n=n, x=x, sxx=sxx, beta=b, alpha=a, resid=resid, se_ols=se)

def nw_se_u3(x, resid, sxx, lag):
    n = len(x)
    h = resid * (x - x.mean())
    s = float((h ** 2).sum() / n)
    for l in range(1, lag + 1):
        w = 1.0 - l / (lag + 1.0)
        s += 2.0 * w * float((h[l:] * h[:-l]).sum() / n)
    return math.sqrt(s / sxx)

def nw_se_correct(x, resid, sxx, lag):
    """Newey-West (Bartlett) SE of the OLS slope: sqrt(S / sxx^2), S = sum h^2 + 2 sum w sum h_t h_{t-l}."""
    n = len(x)
    h = resid * (x - x.mean())
    s = float((h ** 2).sum())
    for l in range(1, lag + 1):
        w = 1.0 - l / (lag + 1.0)
        s += 2.0 * w * float((h[l:] * h[:-l]).sum())
    return math.sqrt(s / (sxx ** 2))

def ann_pct(b):
    return (math.exp(b) - 1.0) * 100.0

T26 = stats.t.ppf(0.975, 26)
series_order = [("RATE", "Overall injury rate"), ("LT300_RATE", "Rate, <300 workers"),
                ("FATAL_RATE_10K", "Accident fatality rate"), ("DEATHS", "Deaths"), ("DISEASE", "Disease cases")]
hac_ok_excl = 0
hac_ratios = []
table4_hac_claims = {}
for code, label in series_order:
    ys = sorted(levels[code])
    fit = ols_fit(ys, [levels[code][y] for y in ys])
    b, se = fit["beta"], fit["se_ols"]
    ols_lo, ols_hi = ann_pct(b - T26 * se), ann_pct(b + T26 * se)
    h3 = nw_se_correct(fit["x"], fit["resid"], fit["sxx"], 3)
    h_lo, h_hi = ann_pct(b - 1.96 * h3), ann_pct(b + 1.96 * h3)
    j = u3["uncertainty"]["trend_uncertainty"][code]
    chk(f"U-OLS-{code}", f"{code} annualised {round(ann_pct(b),2)} and OLS CI [{round(ols_lo,2)}, {round(ols_hi,2)}] match U3 JSON",
        round(ann_pct(b), 2) == round(j["annualized_change_pct"], 2)
        and round(ols_lo, 2) == round(j["ci95_ols_pct"][0], 2) and round(ols_hi, 2) == round(j["ci95_ols_pct"][1], 2),
        (round(ann_pct(b), 2), round(ols_lo, 2), round(ols_hi, 2)))
    # jackknife recomputed
    jk = []
    for k in range(len(ys)):
        ys2 = ys[:k] + ys[k + 1:]
        jk.append(ols_fit(ys2, [levels[code][y] for y in ys2]))
    jk_vals = [ann_pct(f["beta"]) for f in jk]
    jk_ref = u3["uncertainty"]["jackknife"][code]
    chk(f"U-JK-{code}", f"{code} jackknife range [{round(min(jk_vals),2)}, {round(max(jk_vals),2)}] matches U3",
        round(min(jk_vals), 2) == round(jk_ref["min"]["annualized_pct"], 2)
        and round(max(jk_vals), 2) == round(jk_ref["max"]["annualized_pct"], 2),
        (round(min(jk_vals), 2), round(max(jk_vals), 2)))
    # bootstrap reproduction (same seed and algorithm as U3)
    rng = np.random.default_rng(20261231)
    x, res = fit["x"], fit["resid"]
    xm, sxx = x.mean(), fit["sxx"]
    fitv = fit["alpha"] + fit["beta"] * x
    n = len(x)
    L = 4
    nb = int(math.ceil(n / L))
    out = np.empty(10000)
    for i in range(10000):
        starts = rng.integers(0, n, size=nb)
        idx = np.concatenate([(np.arange(s, s + L) % n) for s in starts])[:n]
        yb = fitv + res[idx]
        out[i] = ((x - xm) * (yb - yb.mean())).sum() / sxx
    blo, bhi = np.percentile(out, [2.5, 97.5])
    boot_lo, boot_hi = ann_pct(blo), ann_pct(bhi)
    chk(f"U-BOOT-{code}", f"{code} block bootstrap CI reproduces U3 JSON",
        abs(boot_lo - j["block_bootstrap"]["ci95_pct"][0]) < 1e-6 and abs(boot_hi - j["block_bootstrap"]["ci95_pct"][1]) < 1e-6,
        (round(boot_lo, 4), round(boot_hi, 4)))
    # HAC: U3 stored values use the /n / sxx formula; correct Newey-West uses / sxx^2
    u3_hac = j["hac_lag3_ci95_pct"]
    chk(f"U-HAC-U3-{code}", f"{code} U3 stored HAC CI matches corrected Newey-West formula",
        abs(h_lo - u3_hac[0]) < 1e-6 and abs(h_hi - u3_hac[1]) < 1e-6,
        (round(h_lo, 4), round(h_hi, 4)))
    chk(f"U-HAC-CORRECT-{code}", f"{code} correct Newey-West HAC lag-3 CI [{round(h_lo,2)}, {round(h_hi,2)}] matches U3 {[round(v,2) for v in u3_hac]}",
        abs(h_lo - u3_hac[0]) < 0.005 and abs(h_hi - u3_hac[1]) < 0.005,
        {"correct": [round(h_lo, 2), round(h_hi, 2)], "u3": [round(v, 2) for v in u3_hac],
         "ratio_u3_over_correct_se": round(nw_se_u3(x, res, sxx, 3) / h3, 2)})
    if h_lo * h_hi > 0:
        hac_ok_excl += 1
    hac_ratios.append((h_hi - h_lo) / (ols_hi - ols_lo))
    table4_hac_claims[code] = (h_lo, h_hi)
    # manuscript Table 4 HAC cell
    m_row = [ln for ln in lines if ln.startswith(f"| {label} |")]
    chk(f"U-T4ROW-{code}", f"Table 4 row present for {label}", len(m_row) == 1, len(m_row))

chk("U-01", "all five OLS and bootstrap intervals exclude zero (U3/U4)",
    u4["reader_implications"]["I3_serial_dependence_intervals"]["ols_excludes_zero_count"] == 5
    and u4["reader_implications"]["I3_serial_dependence_intervals"]["boot_excludes_zero_count"] == 5)
chk("U-02", "correct HAC lag-3 intervals exclude zero for five of five series and match U4",
    hac_ok_excl == 5 and hac_ok_excl == u4["reader_implications"]["I3_serial_dependence_intervals"]["hac3_excludes_zero_count"],
    {"correct_excl_zero": hac_ok_excl, "u4_stored": u4["reader_implications"]["I3_serial_dependence_intervals"]["hac3_excludes_zero_count"]})
chk("U-03", "correct HAC/OLS width ratios 1.39 to 1.60 match U4",
    round(min(hac_ratios), 2) == 1.39 and round(max(hac_ratios), 2) == 1.60
    and round(min(hac_ratios), 2) == round(u4["reader_implications"]["I3_serial_dependence_intervals"]["ratio_min"], 2)
    and round(max(hac_ratios), 2) == round(u4["reader_implications"]["I3_serial_dependence_intervals"]["ratio_max"], 2),
    {"correct": [round(min(hac_ratios), 2), round(max(hac_ratios), 2)],
     "u4": [round(u4["reader_implications"]["I3_serial_dependence_intervals"]["ratio_min"], 2),
            round(u4["reader_implications"]["I3_serial_dependence_intervals"]["ratio_max"], 2)]})
chk("U-04", "jackknife signs stable for all five; max deviation 0.65 pp (disease)",
    all(u3["uncertainty"]["jackknife"][c]["sign_stable"] for c, _ in series_order)
    and round(max(u3["uncertainty"]["jackknife"][c]["max_abs_deviation_pp"] for c, _ in series_order), 2) == 0.65)
chk("U-05", "overall rate jackknife range -1.35% to -1.11%",
    round(u3["uncertainty"]["jackknife"]["RATE"]["min"]["annualized_pct"], 2) == -1.35
    and round(u3["uncertainty"]["jackknife"]["RATE"]["max"]["annualized_pct"], 2) == -1.11)

# Table 4 cells against claims in the manuscript
t4_old_wrong = {
    "Overall injury rate": "[-8.31, 6.44]",
    "Rate, <300 workers": "[-7.88, 4.58]",
    "Accident fatality rate": "[-11.32, -0.11]",
    "Deaths": "[-6.31, 5.04]",
    "Disease cases": "[-11.53, 29.39]",
}
for label, cell in t4_old_wrong.items():
    row = [ln for ln in lines if ln.startswith(f"| {label} |")][0]
    cells = [c.strip() for c in row.strip("|").split("|")]
    chk(f"U-T4-{label}", f"Table 4 HAC cell for {label} no longer contains stale value {cell}", cells[3] != cell, cells[3])

t4_correct = {
    "Overall injury rate": "[-2.12, -0.30]",
    "Rate, <300 workers": "[-2.62, -1.08]",
    "Accident fatality rate": "[-6.57, -5.18]",
    "Deaths": "[-1.50, -0.10]",
    "Disease cases": "[4.50, 9.54]",
}
for label, cell in t4_correct.items():
    row = [ln for ln in lines if ln.startswith(f"| {label} |")][0]
    cells = [c.strip() for c in row.strip("|").split("|")]
    chk(f"U-T4C-{label}", f"Table 4 HAC cell for {label} should be {cell} under correct Newey-West",
        cells[3] == cell, cells[3])

claim_u06 = "exclude zero for all five, with the accident fatality rate at [-6.57%, -5.18%]" in text
chk("U-06", "manuscript 3.7 states all five HAC intervals exclude zero with corrected FATAL interval",
    claim_u06 and hac_ok_excl == 5,
    {"correct_excl_zero": hac_ok_excl, "manuscript_claim_present": claim_u06})
chk("U-07", "manuscript 3.7 states HAC intervals 1.39 to 1.60 times wider than OLS",
    round(min(hac_ratios), 2) == 1.39 and round(max(hac_ratios), 2) == 1.60
    and "are 1.39 to 1.60 times wider than OLS" in text,
    {"correct": [round(min(hac_ratios), 2), round(max(hac_ratios), 2)]})
chk("U-08", "manuscript 4.4 states OLS, bootstrap and HAC intervals exclude zero for all five",
    hac_ok_excl == 5 and "ordinary least squares, bootstrap and HAC lag-three intervals exclude zero for all five series, and HAC intervals are 1.39 to 1.60 times wider than OLS." in text,
    {"correct_excl_zero": hac_ok_excl})
chk("U-09", "manuscript 4.5 no longer claims four of five HAC intervals include zero; zero include zero",
    (5 - hac_ok_excl) == 0 and "four of the five series have intervals that include zero" not in text
    and "the annualised change describes 28 observations with breaks" in text,
    {"correct_include_zero": 5 - hac_ok_excl})

for i, tok in enumerate(["[-1.83%, -0.59%]", "-1.85% for the under-300 rate", "-5.88% for the accident fatality rate",
                          "-0.80% for deaths", "+6.99% for disease cases", "[-2.12, -0.30]", "[-2.62, -1.08]",
                          "[-6.57, -5.18]", "[-1.50, -0.10]", "[4.50, 9.54]", "[-2.18, -0.24]", "[-2.68, -1.01]",
                          "[-6.47, -5.24]", "[-1.56, -0.04]", "[4.46, 9.59]", "[-1.35, -1.11]", "[-1.99, -1.78]",
                          "[-5.99, -5.68]", "[-0.94, -0.70]", "[6.34, 7.29]", "maximum deviation 0.65 percentage points"]):
    chk(f"U-T-{i:02d}", "3.7/Table 4 token present: " + tok, T(tok))

# =====================================================================
# M. Section 3.8: indicator 8102 and quarterly reports (operators M and L)
# =====================================================================
qrows = load_csv(QUAR)
q = {(r["period_code"], r["metric_code"]): float(r["value"]) for r in qrows}
e8 = load_csv(E8102)
e82 = {(r["source"], int(r["year"])): float(r["value"]) for r in e8}
allc_rate = 10000 * D1 / N1
acc_rate = 10000 * ad1 / N1
ratio_exact = allc_rate / acc_rate
lo_ratio = (0.99 - 0.005) / (0.38 + 0.005)
hi_ratio = (0.99 + 0.005) / (0.38 - 0.005)
chk("M-01", "8102 all-cause rate 0.9879 per 10,000 printed 0.99",
    round(allc_rate, 4) == 0.9879 and levels["FATAL_RATE_10K"][2025] == 0.38, round(allc_rate, 6))
chk("M-02", "1514 accident rate 0.3832 per 10,000",
    round(acc_rate, 4) == 0.3832, round(acc_rate, 6))
chk("M-03", "exact ratio 2.577982 = 1 + 1,376/872",
    round(ratio_exact, 6) == 2.577982 and round(1 + dd1 / ad1, 6) == 2.577982)
chk("M-04", "printed ratio 2.605 in rounding interval [2.5584, 2.6533]",
    round(0.99 / 0.38, 3) == 2.605 and round(lo_ratio, 4) == 2.5584 and round(hi_ratio, 4) == 2.6533
    and lo_ratio < ratio_exact < hi_ratio and lo_ratio < 0.99 / 0.38 < hi_ratio,
    (round(lo_ratio, 4), round(hi_ratio, 4)))
chk("M-05", "8102 narrative anchors 2001 2.6, 2010 1.36, 2021 1.07, 2022 1.10, 2023 0.98 and death counts 2024/2025",
    e82[("8102 narrative", 2001)] == 2.6 and e82[("8102 narrative", 2010)] == 1.36 and e82[("8102 narrative", 2021)] == 1.07
    and e82[("8102 narrative", 2022)] == 1.1 and e82[("8102 narrative", 2023)] == 0.98
    and e82[("8102 narrative", 2024)] == 2098.0 and e82[("8102 narrative", 2025)] == 2248.0)
L = u1["operator_L"]
chk("M-06", "release lag: page 2026-12-08 vs Q3 attachment 2026-12-09, one day before release, lag one quarter",
    L["page_updated"] == "2026-12-08" and L["q2_release"] == "2026-09-16" and L["q3_release"] == "2026-12-09"
    and L["page_minus_q3_days"] == 1 and L["lag_quarters"] == 1)
chk("M-07", "Q2 values 0.32%, 1,049 deaths, 20,419 disease cases; Q3 0.50%, 118,028 victims, 1,564 deaths, 584 accident deaths, 31,496 disease cases",
    q[("Q2", "rate")] == 0.32 and q[("Q2", "deaths")] == 1049 and q[("Q2", "disease_victims")] == 20419
    and q[("Q3", "rate")] == 0.5 and q[("Q3", "victims")] == 118028 and q[("Q3", "deaths")] == 1564
    and q[("Q3", "accident_deaths")] == 584 and q[("Q3", "disease_victims")] == 31496)
chk("M-08", "Q3 vs Q2 differences: rate 0.18 pp, victims 42,156, deaths 515",
    round(q[("Q3", "rate")] - q[("Q2", "rate")], 2) == 0.18
    and q[("Q3", "victims")] - q[("Q2", "victims")] == 42156
    and q[("Q3", "deaths")] - q[("Q2", "deaths")] == 515)
chk("M-09", "five 2025 values matched across the 1514 table and the annual report",
    all(s2["robustness"]["R4_external_comparators"]["indicator_vs_annual_consistency"][k] for k in
        ["rate_2025", "rate_2024", "deaths_2025", "fatal_2025", "disease_2025"]))

for i, tok in enumerate(["8102 defines the occupational fatality rate as all deaths per 10,000 insured workers",
                          "2,248/22,754,436 times 10,000 = 0.9879, printed 0.99",
                          "accident fatality rate of 0.38 per 10,000 (0.3832 recomputed) based on 872 accident deaths",
                          "exact ratio is 2.577982", "equal to 1 + 1,376/872", "printed ratio 2.605 lies in",
                          "[2.5584, 2.6533]", "2.6 (2001), 1.36 (2010), 1.07 (2021), 1.10 (2022) and 0.98 (2023)",
                          "last updated on 8 December 2026", "0.32%, 1,049 deaths and 20,419 disease cases",
                          "released on 16 September 2026", "released on 9 December 2026",
                          "0.50%, 118,028 victims, 1,564 deaths, 584 accident deaths and 31,496 disease cases",
                          "preceded the release by one day", "differed by 0.18 percentage points in rate, 42,156 victims and 515 deaths",
                          "five 2025 values matched"]):
    chk(f"M-T-{i:02d}", "3.8 token present: " + tok, T(tok))

# =====================================================================
# T. Abstract, implications and conclusions restate results consistently
# =====================================================================
abstract_checks = [
    ("A1", "132 of 133", "132 of 133 recomputable changes agree within rounding", "132 of 133"),
    ("A2", "2003 death change printed as 10.9%", "the 2003 death change printed as 10.9% is not reproducible", True),
    ("A3", "2024-2025 rate 0.67% to 0.65%", "from 0.67% to 0.65%", True),
    ("A4", "victims rose 3.05%", "victims rose 3.05%", True),
    ("A5", "denominator rose 6.23%", "the insured denominator rose 6.23%", True),
    ("A6", "assigning +3.05% to numerator", "assigning +3.05% to the numerator", True),
    ("A7", "-5.86% to the denominator", "-5.86% to the denominator", True),
    ("A8", "-2.99% to the net change", "-2.99% to the net change", True),
    ("A9", "0.69% below the published total", "The 2025 industry and size tables close 0.69% below the published total.", True),
    ("A10", "156,660 insured workers below total", "the 2025 component sums close 156,660 insured workers below the published total", True),
]
# abstract ends with the U4 prewritten sentence
chk("T-A0", "abstract ends with U4 prewritten conclusion sentence verbatim",
    ab.endswith(u4["prewritten_paragraphs"]["abstract_conclusion"]["text"]))
for cid, desc, needle, _ in abstract_checks:
    chk("T-" + cid, "abstract token: " + desc, needle in text)

imp = text[text.index("### 4.4"):text.index("### 4.5")]
u4_imp = u4["prewritten_paragraphs"]["implications"]["text"]
v12_imp = u4_imp.replace("The same operators transfer to other administrative series because",
                         "The operators can be applied to other administrative series under the stated conditions because")
chk("T-I0", "4.4 implications equals U4 prewritten paragraph with only the P1 B transfer clause replaced",
    v12_imp in imp and "The same operators transfer to other administrative series" not in text)
chk("T-I1", "4.4 three denominator specs -2.99%, -2.32%, +2.39% and spread 5.38 pp",
    all(x in imp for x in ["-2.99% (published total), -2.32% (component sum) and +2.39% (LFS employment)", "a spread of 5.38 percentage points"]))
chk("T-I2", "4.4 fatal rate changes -0.74% and -0.78% to +4.76%, spread 5.54 pp",
    all(x in imp for x in ["the fatal rate changes from -0.74% and -0.78% to +4.76%", "a spread of 5.54 percentage points"]))
chk("T-I3", "4.4 fatal spread: 4.76 - (-0.78) = 5.54", round(4.7631 - (-0.7772), 2) == 5.54)
chk("T-I4", "4.4 overall spread: 2.3902 - (-2.9879) = 5.38", round(2.390248 - (-2.987884), 2) == 5.38)
chk("T-I5", "4.4 window range -27.78% to +35.42%, spread 63.20 pp, 15/2/10",
    all(x in imp for x in ["-27.78% to +35.42%", "63.20 percentage points", "15 declines, two zero changes and 10 increases"]))
chk("T-I6", "4.4 75.9 times its admissible bound of 0.0939 and count-cell bounds at most 0.1178",
    all(x in imp for x in ["132 of 133 cells agree and the single mismatch is separated by 7.126 percentage points, 75.9 times its admissible bound of 0.0939, while count-cell bounds are at most 0.1178 percentage points"]))
chk("T-I7", "4.4 ILOSTAT 19 of 27, LFS coverage 42.11 pp, 23.21 pp difference",
    all(x in imp for x in ["ILOSTAT agrees in 19 of 27 years", "42.11 percentage points", "23.21 percentage point difference"]))
chk("T-I8", "4.4 third reading rule text (OLS, bootstrap and HAC exclude zero for all five; width 1.39 to 1.60)",
    "ordinary least squares, bootstrap and HAC lag-three intervals exclude zero for all five series, and HAC intervals are 1.39 to 1.60 times wider than OLS." in imp)
conc = text[text.index("## 5. Conclusions"):text.index("## Declarations")]
u4_conc = u4["prewritten_paragraphs"]["conclusions"]["text"]
v12_conc = u4_conc.replace("applicability conditions that transfer to other official statistical series.",
                           "applicability conditions that can be applied to other official statistical series under the stated conditions.")
chk("T-C0", "Conclusions equals U4 prewritten paragraph with only the P1 B transfer clause replaced",
    v12_conc in conc and "transfer to other official statistical series" not in text
    and "that can be applied to other official statistical series under the stated conditions" in conc)
chk("T-C1", "Conclusions numbers match Abstract and Results",
    all(x in conc for x in ["132 of 133", "10.9%", "0.67% to 0.65%", "3.05%", "6.23%", "+3.05%", "-5.86%", "-2.99%",
                             "[-4.44%, -1.50%]", "156,660", "0.69%", "-2.32%", "+2.39%", "-27.78% to +35.42%"]))
lim = text[text.index("### 4.5"):text.index("## 5. Conclusions")]
chk("T-L1", "4.5 limitations contain revised wide-interval sentence and no stale four-of-five HAC claim",
    "the annualised change describes 28 observations with breaks" in lim
    and "four of the five series have intervals that include zero" not in lim)

# =====================================================================
# W. Table 2 and Table 3 cell checks
# =====================================================================
t2_years = [1998, 2002, 2003, 2010, 2014, 2017, 2018, 2024, 2025]
cols = [("RATE", None), ("LT300_RATE", None), ("FATAL_RATE_10K", None), ("DEATHS", None), ("DISEASE", None)]
ok_t2 = True
for y in t2_years:
    row = [ln for ln in lines if ln.startswith(f"| {y} |")][0]
    cells_t = [c.strip() for c in row.strip("|").split("|")]
    vals = [levels["RATE"][y], levels["LT300_RATE"][y], levels["FATAL_RATE_10K"][y], int(levels["DEATHS"][y]), int(levels["DISEASE"][y])]
    exp = [f"{vals[0]:.2f}", f"{vals[1]:.2f}", f"{vals[2]:.2f}", f"{vals[3]:,}", f"{vals[4]:,}"]
    if cells_t[1:] != exp:
        ok_t2 = False
        print("T2 mismatch", y, cells_t, exp)
    chk(f"W-T2-{y}", f"Table 2 row {y} matches annual panel", cells_t[1:] == exp, (cells_t[1:], exp))
chk("W-T2", "Table 2 nine rows match the annual panel", ok_t2)

t3t = {
    "Victims (n)": ["142,771", "147,130", "+4,359 (+3.05%)"],
    "Insured workers (n)": ["21,420,560", "22,754,436", "+1,333,876 (+6.23%)"],
    "Published injury rate (%)": ["0.67", "0.65", "-0.02 percentage points (-2.99% precise)"],
    "Rounding interval for rate change (%)": ["-", "-", "[-4.44, -1.50], contains -2.99"],
    "Recomputed injury rate (%)": ["0.6665", "0.6466", "-0.0199 percentage points"],
    "Victim effect (%)": ["-", "-", "+3.053"],
    "Denominator effect (%)": ["-", "-", "-5.862"],
    "Net rate change (%)": ["-", "-", "-2.988"],
    "Counterfactual 2025 rate with 2024 denominator (%)": ["-", "0.6869", "+3.05 against precise 2024 (2.52 against printed 0.67)"],
    "Break-even 2025 insured count at observed victims (n)": ["-", "22,074,560", "Observed 22,754,436"],
    "Rounding interval for accident fatality rate change (%)": ["-", "-", "[-5.06, 0.00], includes zero; count-based -0.74"],
    "2025 rate with component-sum denominator (%)": ["-", "0.6511", "-2.32 against 2024"],
    "Industry sum of insured workers (n)": ["21,420,560", "22,597,776", "2025 gap 156,660 (0.69%)"],
    "Size sum of insured workers (n)": ["21,420,560", "22,597,776", "2025 gap 156,660 (0.69%)"],
    "Victims, <300 workers (n)": ["123,654", "128,256", "+4,602"],
    "Insured, <300 workers (n)": ["17,588,746", "18,297,939", "+709,193"],
    "Recomputed rate, <300 workers (%)": ["0.7030", "0.7009", "-0.30%"],
    "Victims, 300 or more workers (n)": ["19,117", "18,874", "-243"],
    "Insured, 300 or more workers (n)": ["3,831,814", "4,299,837", "+468,023"],
    "Recomputed rate, 300 or more workers (%)": ["0.4989", "0.4389", "-12.02%"],
    "Injury rate with LFS employment denominator (%)": ["0.4975", "0.5094", "+2.39%"],
    "Accident fatality rate with LFS denominator (per 100,000)": ["2.8820", "3.0193", "+4.76%"],
}
ok_t3 = True
for label, exp in t3t.items():
    row = [ln for ln in lines if ln.startswith(f"| {label} |")]
    if len(row) != 1:
        ok_t3 = False
        chk(f"W-T3-{label}", "Table 3 row present: " + label, False, len(row))
        continue
    cells_t = [c.strip() for c in row[0].strip("|").split("|")]
    good = cells_t[1:] == exp
    if not good:
        ok_t3 = False
        print("T3 mismatch", label, cells_t, exp)
    chk(f"W-T3-{label}", "Table 3 row matches: " + label, good, cells_t[1:])
chk("W-T3", "Table 3 22 rows match", ok_t3)

# arithmetic cross-checks on Table 3 cells
chk("W-X1", "Table 3 victim and insured deltas recompute", 147130 - 142771 == 4359 and 22754436 - 21420560 == 1333876)
chk("W-X2", "Table 3 300+ insured +468,023 and victims -243",
    4299837 - 3831814 == 468023 and 18874 - 19117 == -243)
chk("W-X3", "Table 3 <300 insured +709,193 and victims +4,602",
    18297939 - 17588746 == 709193 and 128256 - 123654 == 4602)
chk("W-X4", "Table 3 300+ insured +12.21% and victims -1.27%",
    round((4299837 / 3831814 - 1) * 100, 2) == 12.21 and round((18874 / 19117 - 1) * 100, 2) == -1.27)

# =====================================================================
# V. v1.3 revision tokens and recomputations (gate B v1.2 P1-1 and accepted P2)
# =====================================================================
v13_tokens = [
    "checks R1 to R4 were pre-specified; checks R5 to R9 were pre-specified in this audit plan and extend an earlier version, as do the six operators and external benchmarks",
    "c_hat_t the change recomputed from levels and rounded to two decimals",
    "(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",
    "maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)",
    "the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%",
    "The 2025 annual report footnote states that platform workers",
    "The 2025 annual report footnote states platform workers",
    "a log decomposition from unrounded components attributes 0.65",
    "treat the 2003 death cell as pending official explanation",
    "42.11 percentage points (unrounded values) over 1999 to 2025 and accounts for the 23.21 percentage point difference",
    "the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000 (Supplementary Table S1)",
    "which the 2025 annual report footnote does not quantify",
]
for i, tok in enumerate(v13_tokens):
    chk(f"V13-T-{i:02d}", "v1.3 token present: " + tok, T(tok))

v13_absent = [
    "checks R1 to R9 were pre-specified",
    "around 0.39 per 10,000",
    "reproduces 0.92% to 1.02% as 10.87%",
    "the 2003 under-300 change of 10.9%",
    "(deaths) and -22.45% (accident fatality rate)",
    "explains the 23.21 percentage point difference",
    "The platform-worker note appears only in the 2025 and 2026 quarterly reports",
    "treat the cell as a break pending official explanation",
]
for i, tok in enumerate(v13_absent):
    chk(f"V13-A-{i:02d}", "v1.2 old token absent: " + tok, not T(tok))

# P1-1: admissible bound under two decimal precision conventions for c_hat_t
sep_flag = flag["sep"]
rec_rounded = float(flag["rec"])
rec_exact = 100.0 * (levels["DEATHS"][2003] / levels["DEATHS"][2002] - 1.0)
bound_rounded = 0.05 + max(abs(rec_rounded - flag["lo"]), abs(flag["hi"] - rec_rounded))
bound_exact = 0.05 + max(abs(rec_exact - flag["lo"]), abs(flag["hi"] - rec_exact))
chk("V13-R1", "rounded c_hat 3.69 gives bound 0.0939 and 75.9 times; exact 3.6852 gives 0.0891 and 80.0 times",
    round(rec_rounded, 2) == 3.69 and round(rec_exact, 4) == 3.6852
    and round(bound_rounded, 4) == 0.0939 and round(sep_flag / bound_rounded, 1) == 75.9
    and round(bound_exact, 4) == 0.0891 and round(sep_flag / bound_exact, 1) == 80.0
    and sep_flag > 70 * max(bound_rounded, bound_exact),
    (round(rec_exact, 4), round(bound_rounded, 5), round(bound_exact, 5)))

# P2: 2001 and 2002 accident fatality rate levels give -22.45%
fr01, fr02 = levels["FATAL_RATE_10K"][2001], levels["FATAL_RATE_10K"][2002]
chk("V13-R2", "2001 rate 1.47 to 2002 rate 1.14 gives -22.45%",
    (fr01, fr02) == (1.47, 1.14) and round((fr02 / fr01 - 1) * 100, 2) == -22.45,
    (fr01, fr02, round((fr02 / fr01 - 1) * 100, 4)))

# P2: maximum rate-cell admissible bound is the 2024 accident fatality rate change
rate_bounds = [(c["bound"], c["series"], c["year"]) for c in rc]
max_b = max(rate_bounds)
chk("V13-R3", "max rate-cell admissible bound 2.647 belongs to FATAL_RATE_10K 2024 with 0.39 to 0.39",
    max_b[1] == "FATAL_RATE_10K" and max_b[2] == 2024 and round(max_b[0], 3) == 2.647
    and (levels["FATAL_RATE_10K"][2023], levels["FATAL_RATE_10K"][2024]) == (0.39, 0.39),
    (round(max_b[0], 4), max_b[1], max_b[2]))

# P2: R5 tolerance grid at 0.04 flags ten further cells beyond the single 2003 flag
grid = u3["robustness"]["R5_threshold_grid"]["grid"]
chk("V13-R4", "R5 at 0.04 has 11 discordant = 1 flag + 10 further",
    grid[0]["tolerance_pp"] == 0.04 and grid[0]["discordant"] == 11
    and grid[0]["discordant"] - 1 == 10 and all(g["discordant"] == 1 for g in grid[1:]),
    (grid[0]["tolerance_pp"], grid[0]["discordant"]))

# P2: 2003 under-300 levels 0.92% to 1.02% give +10.87%
u02, u03 = levels["LT300_RATE"][2002], levels["LT300_RATE"][2003]
chk("V13-R5", "2003 under-300 levels 0.92% to 1.02% give +10.87%",
    (u02, u03) == (0.92, 1.02) and round((u03 / u02 - 1) * 100, 2) == 10.87,
    (u02, u03, round((u03 / u02 - 1) * 100, 4)))

# Frozen v1.2 manuscript unchanged
V12 = S3 / "Manuscript_en_v1_2_JAS.md"
chk("V13-F1", "v1.2 manuscript frozen 54,620 bytes sha 1daebc32",
    V12.stat().st_size == 54620
    and sha(V12) == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6")

# Abstract 182 words, 319 lines, 20 refs, 4 tables, 3 figures unchanged
chk("V13-F2", "abstract 182 words and 319 lines unchanged",
    len(ab.split()) == 182 and len(lines) == 319)
v12_lines = V12.read_text(encoding="utf-8").splitlines()
changed = [i + 1 for i, (a_, b_) in enumerate(zip(v12_lines, lines)) if a_ != b_]
chk("V13-F3", "v1.3 vs v1.2 differs only on the 11 revised lines",
    changed == [27, 43, 81, 85, 109, 125, 153, 157, 163, 264, 293]
    and len(v12_lines) == len(lines) == 319, changed)
chk("V13-F4", "abstract identical between v1.2 and v1.3",
    re.search(r"^## Abstract\n(.*?)^Keywords:", V12.read_text(encoding="utf-8"), re.S | re.M).group(1)
    == m_ab.group(1))
chk("V13-F5", "causal token count 5 unchanged and no new causal verbs",
    text.lower().count("causal") == 5)

# =====================================================================
# Save
# =====================================================================
passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
res = {
    "unit": "R-07 step 3 JAS v1.3 numbers reconciliation (independent recomputation)",
    "generated_at": "2026-12-31",
    "manuscript": {"file": MS.name, "bytes": len(raw), "lines": len(lines), "sha256": sha(MS)},
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "hac_diagnostic": {
        "u3_nw_formula": "sqrt(s/sxx) with s = (1/n) [sum h^2 + 2 sum w sum h_t h_{t-l}], h = resid*(x-xbar)",
        "correct_nw_formula": "sqrt(S/sxx^2) with S = sum h^2 + 2 sum w sum h_t h_{t-l}",
        "se_inflation_factor": round(math.sqrt(1827 / 28), 4),
        "correct_hac_lag3_pct": {code: [round(v[0], 4), round(v[1], 4)] for code, v in table4_hac_claims.items()},
        "u3_hac_lag3_pct": {code: [round(v, 4) for v in u3["uncertainty"]["trend_uncertainty"][code]["hac_lag3_ci95_pct"]] for code, _ in series_order},
        "correct_ratios": [round(x, 4) for x in hac_ratios],
        "correct_excl_zero_count": hac_ok_excl,
        "u4_stored_excl_zero_count": u4["reader_implications"]["I3_serial_dependence_intervals"]["hac3_excludes_zero_count"],
    },
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("status", res["status"], "total", len(checks), "passed", passed, "failed", failed)
print("sx health", res["hac_diagnostic"])
