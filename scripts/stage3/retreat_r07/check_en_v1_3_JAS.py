# -*- coding: utf-8 -*-
"""Deterministic verification for R-07 step 3 v1.3 minor revision: Manuscript_en_v1_3_JAS.md (Gate B v1.2 P1-1 and accepted P2 wording applied) (JAS standard)."""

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

import hashlib, json, re, sys, datetime
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
STAGE3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
SRC = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
MS = STAGE3 / "Manuscript_en_v1_3_JAS.md"
OUT = SRC / "check_en_v1_3_JAS_result.json"

checks = []


def chk(cid, desc, cond, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read(p):
    return Path(p).read_text(encoding="utf-8")


t = read(MS)
lines = t.splitlines()
raw = MS.read_bytes()

# ---------- frozen inputs unchanged ----------
frozen = [
    ("v0.6", STAGE3 / "Manuscript_draft_v0.6.md", "97e8f5f1187ae7c5", 36528),
    ("U1 json", STAGE3 / "upgrade_U1_framework_JAS.json", "c472845a4ea954ac", 10811),
    ("U2 json", STAGE3 / "upgrade_U2_external_benchmark_JAS.json", "aad029d8967320bd", 27000),
    ("U3 json", STAGE3 / "upgrade_U3_uncertainty_robustness_JAS.json", "c4f3ea4309c940cb", 24438),
    ("U4 json", STAGE3 / "upgrade_U4_claim_calibration_JAS.json", "d021ef1810f4cc33", 53836),
    ("U5 json", STAGE3 / "upgrade_U5_selfcitations_JAS.json", "683a5015e2a70d55", 32736),
    ("U6 json", STAGE3 / "upgrade_U6_innovation_JAS.json", "5bfd59ddc1a4dc18", 11280),
    ("创新性评估", STAGE3 / "创新性评估.md", "4e13af364cea8c0a", 22626),
    ("目标刊推荐", STAGE3 / "目标刊推荐_改投_JAS_20261231.md", "f5e0e00a6abf", 41806),
]
frozen.insert(0, ("v1.1", STAGE3 / "Manuscript_en_v1_1_JAS.md", "aea4b9f6dc2a56d5", 54407))
frozen.insert(0, ("v1.2", STAGE3 / "Manuscript_en_v1_2_JAS.md", "1daebc3226123a03", 54620))
for i, (nm, p, pref, sz) in enumerate(frozen):
    chk(f"F-{i:02d}", f"{nm} unchanged {pref} {sz} bytes",
        p.exists() and p.stat().st_size == sz and sha(p).startswith(pref),
        (p.stat().st_size if p.exists() else None, sha(p)[:16] if p.exists() else None))

# ---------- manuscript structure ----------
chk("S-01", "manuscript exists, UTF-8, non-empty", len(raw) > 45000, len(raw))
chk("S-01b", "manuscript 54,934 bytes and 319 lines", len(raw) == 54934 and len(lines) == 319, (len(raw), len(lines)))
chk("S-02", "line count", len(lines) > 250, len(lines))
title = lines[0]
chk("S-03", "JAS title names six measurement operators and 1998-2025",
    title.startswith("# ") and "Six measurement operators" in title and "1998-2025" in title and "South Korea" in title, title)

m_ab = re.search(r"^## Abstract\n(.*?)^Keywords:", t, re.S | re.M)
chk("S-04", "Abstract section present", bool(m_ab))
ab_raw = m_ab.group(1).strip()
ab_flat = " ".join(ab_raw.split())
ab_words = len(ab_flat.split())
chk("S-05", "unstructured abstract <= 200 words", ab_words <= 200 and "Objectives" not in ab_raw and "**" not in ab_raw, ab_words)
chk("S-05b", "abstract 182 words", ab_words == 182, ab_words)
kw_line = [l for l in lines if l.startswith("Keywords:")][0]
kws = [x.strip() for x in kw_line.split(":", 1)[1].split(";") if x.strip()]
chk("S-06", "keywords <= 6 and >= 3", 3 <= len(kws) <= 6, len(kws))
chk("S-07", "six keywords are JAS-oriented",
    set(kws) == {"measurement audit", "rounding intervals", "reporting breaks", "official statistics", "data quality", "occupational injuries"}, kws)

m_i = re.search(r"^## 1\. Introduction", t, re.M)
m_d = re.search(r"^## Declarations", t, re.M)
body = t[m_i.start():m_d.start()]
body_words = len(body.split())
chk("S-08", "body word count 5,562 (v1.3 minor revision, 20-page budget)", 5000 <= body_words <= 5620, body_words)
_chk_t2c = len(t[:t.index("## Declarations")].split())
chk("S-08b", "title to Conclusions <= 5,850 words (20-page budget)", _chk_t2c <= 5850, _chk_t2c)

need_heads = [
    "## 1. Introduction", "## 2. Methods", "## 3. Results", "## 4. Discussion", "## 5. Conclusions",
    "## Declarations", "## References", "## Tables", "## Figure legends",
    "### 2.1 Study design and reporting", "### 2.2 Data sources and frozen files",
    "### 2.3 Definitions and outcome measures", "### 2.4 Six-operator measurement audit framework",
    "### 2.5 External official benchmarks", "### 2.6 Uncertainty quantification",
    "### 2.7 Robustness and sensitivity analyses", "### 2.8 Historical verification and independent checks",
    "### 3.1 Structure and internal arithmetic of the 1514 table",
    "### 3.2 Long-term patterns and dependence on the starting year",
    "### 3.3 The 2025 rate change: numerator, denominator and rounding bounds",
    "### 3.4 Denominator closure and sector composition",
    "### 3.5 Definitional breaks and direction concordance",
    "### 3.6 External official benchmarks", "### 3.7 Uncertainty and sensitivity of trends",
    "### 3.8 Comparison with indicator 8102 and quarterly reports",
    "### 4.1 Principal findings", "### 4.2 Relation to previous work",
    "### 4.3 Interpreting the denominator gap and the 2018 jump",
    "### 4.4 Implications for statistical practice and official statistics", "### 4.5 Limitations",
]
for i, h in enumerate(need_heads):
    chk(f"H-{i:02d}", "heading present: " + h, h in t)

chk("C-01", "OEM Key messages box removed", "Key messages" not in t)
chk("C-02", "no overclaim token 'driven by'", "driven by" not in t.lower())
chk("C-03", "no 'reflects'", "reflects" not in t.lower())
chk("C-04", "no bare 'significant'", "significant" not in t.lower())
chk("C-05", "no 'due to', 'caused by', 'led to', 'resulted in'",
    all(x not in t.lower() for x in ["due to", "caused by", "led to", "resulted in"]))
chk("C-06", "no 'not ... but' contrast pattern",
    len(re.findall(r"\bnot\b[^.]{0,80}\bbut\b", t, re.I)) == 0,
    re.findall(r"\bnot\b[^.]{0,80}\bbut\b", t, re.I)[:3])
chk("C-07", "no Chinese punctuation / placeholder",
    all(x not in t for x in ["——", "；", "……", "TODO", "待补", "待确认", "???"]))
chk("C-08", "single-author declarations and no co-author/identity tokens",
    all(x not in t for x in [ID_COAUTHOR, ID_COAUTHOR_FULL, ID_HANDLE, ID_PHONE, ID_QQ, ID_EMAIL_DOMAIN]))
chk("C-09", "singular contributions sentence present",
    "**Authors' contributions** The author designed the study" in t)
chk("C-10", "data/code availability and AI disclosure present",
    "**Data availability**" in t and "**Code availability**" in t and "**Use of artificial intelligence**" in t)
chk("C-11", "analysis plan pre-specified statement present",
    "The analysis plan was fixed before the operator calculations" in t)
chk("C-12", "STROBE reporting statement present", "STROBE" in t)
chk("C-13", "causal wording only in negated boundary statements",
    all(x not in t.lower() for x in ["causes ", "caused "])
    and t.count("causal") == 5
    and all(x in t for x in ["test causal effects", "do not identify causal effects", "not a causal effect of the rule",
                             "no individual records, imputation or causal estimation", "does not infer motives or causal effects"]))
chk("C-14", "no explicit em dash", "—" not in t)
chk("C-15", "L75 internal pipeline code removed (no U1 to U3 scripts; 203 verification assertions)",
    "U1 to U3" not in t and "203 assertions" not in t and "203 verification assertions" in t)
chk("C-16", "body compressed at least 1,690 words below v1", 7261 - body_words >= 1690, 7261 - body_words)

# ---------- locked prewritten and U5 blocks ----------
u4 = json.loads(read(STAGE3 / "upgrade_U4_claim_calibration_JAS.json"))
u4_concl_old = u4["prewritten_paragraphs"]["conclusions"]["text"]
u4_impl_old = u4["prewritten_paragraphs"]["implications"]["text"]
u4_concl_new = u4_concl_old.replace("that transfer to other official statistical series.", "that can be applied to other official statistical series under the stated conditions.")
u4_impl_new = u4_impl_old.replace("The same operators transfer to other administrative series because each operator states", "The operators can be applied to other administrative series under the stated conditions because each operator states")
chk("L-U4-abstract_conclusion", "U4 prewritten abstract conclusion verbatim", u4["prewritten_paragraphs"]["abstract_conclusion"]["text"] in t)
chk("L-U4-conclusions", "U4 conclusions differ only in the P1 B transfer clause", u4_concl_new in t and u4_concl_old not in t)
chk("L-U4-implications", "U4 implications differ only in the P1 B transfer clause", u4_impl_new in t and u4_impl_old not in t)
u5 = json.loads(read(STAGE3 / "upgrade_U5_selfcitations_JAS.json"))
ins = u5["C_placement_and_draft_blocks"]["inserted_sentences"]
for k, s in ins.items():
    chk("L-U5-" + k, f"U5 locked block {k} verbatim", s in t)
chk("L-U4-abs", "abstract conclusion sentence is final sentence of abstract",
    ab_flat.rstrip().endswith(u4["prewritten_paragraphs"]["abstract_conclusion"]["text"]))
chk("L-U4-impl", "Implications paragraph with P1 B clause opens 4.4",
    u4_impl_new in body.split("### 4.4")[1][:2200])

# ---------- Gate B v1.1 -> v1.2 required changes ----------
v12_required = [
    "The admissible rounding bound is B_t = h/2 + max(|c_hat_t - inf(I_t)|, |sup(I_t) - c_hat_t|)",
    "0.0939 for the 2003 death cell; at most 0.1178 among the 52 consistent count cells",
    "75.9 times the admissible bound of 0.0939",
    "g = 156,660/22,754,436 = 0.6885%",
    "133 printed recomputable cells",
    "(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",
    "The two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133",
    "reference-group workers 21,420,560 and 22,754,436",
    "approximately the printed 10.9%",
    "(ILOSTAT, 2026) in 1999",
    "unrounded values",
    "The operators can be applied to other administrative series under the stated conditions because each operator states",
    "that can be applied to other official statistical series under the stated conditions",
    "descriptive trend bounds for temporal variation and serial dependence in a deterministic series; they are non-inferential",
    "### Table 4. Descriptive trend bounds for the five annual series, 1998-2025",
    "These descriptive trend bounds describe temporal variation and serial dependence in a deterministic published series and are non-inferential",
    "The HAC/OLS width ratio is 1.39 to 1.60 from unrounded endpoints",
    "not Cohen's kappa",
    "treat the 2003 death cell as pending official explanation",
    "The 2003 death change remains unresolved",
    "not the number of platform workers",
    "which the 2025 annual report footnote does not quantify",
    "model API and local scripting environment",
    "formalises a measurement-audit framework with six operators",
    "six-operator measurement-audit protocol with explicit identities, rounding intervals and applicability conditions",
]
for i, s in enumerate(v12_required):
    chk(f"V12-REQ-{i:02d}", "v1.2 required string: " + s[:46], s in t)
v12_absent = [
    "admissible bound of 0.094", "maximum 0.05", "close to 10.9%", "hard break",
    "The same operators transfer", "that transfer to other official statistical series.",
    "22,754,436 and 21,420,560", "a transferable operator set", "transferable operator",
    "measurement audit with six operators", "statistical measurement-audit method",
    "Trend uncertainty for the five annual series",
    "may reflect platform workers or other unallocated insured groups",
    "The intervals describe temporal variation and serial dependence in a deterministic published series",
]
for i, s in enumerate(v12_absent):
    chk(f"V12-ABS-{i:02d}", "superseded v1.1 string absent: " + s[:46], s not in t)
chk("V12-01", "no 'novel' wording in manuscript", "novel" not in t.lower())
chk("V12-02", "P1 D labels in 2.6 and Table 4", all(x in t for x in [
    "descriptive trend bounds", "non-inferential", "Table 4. Descriptive trend bounds"]))
chk("V12-03", "P1 C positioning wording: framework/protocol, no methodological novelty claim",
    "formalises a measurement-audit framework with six operators" in t
    and "six-operator measurement-audit protocol" in t)
chk("V12-04", "P1 A admissible bound definition and two values in 2.4",
    "admissible rounding bound is B_t" in t and "0.0939 for the 2003 death cell" in t
    and "at most 0.1178 among the 52 consistent count cells" in t)
chk("V12-05", "kappa note not Cohen's kappa in Table 1 B row",
    "kappa = sign(s_t0) epsilon (not Cohen's kappa)" in t)
chk("V12-06", "P1 B claims removed and applicability conditions stated",
    "can be applied to other administrative series under the stated conditions" in t
    and "can be applied to other official statistical series under the stated conditions" in t)
chk("V12-07", "printed cell distinction and tolerance grid clarification",
    "133 printed recomputable cells" in t and "two were printed blanks" in t
    and "R5 flags the same cell from 0.05 to 0.50" in t and "maximum 0.05" not in t)
chk("V12-08", "2002 blanks outside 133 and printed in Table 2 note retained",
    "The two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133" in t)
chk("V12-09", "reference-worker order fixed 2024 then 2025", "workers 21,420,560 and 22,754,436" in t)
chk("V12-10", "11.06% labelled approximately", "approximately the printed 10.9%" in t and "close to 10.9%" not in t)
chk("V12-11", "ILOSTAT citation near LFS coverage sentence", "LFS employment (ILOSTAT, 2026) in 1999" in t)
chk("V12-12", "unrounded values noted for coverage and log decomposition", "(+42.11 percentage points; unrounded values)" in t)
chk("V12-13", "HAC/OLS ratio from unrounded endpoints in Table 4 note", "1.39 to 1.60 from unrounded endpoints" in t)
chk("V12-14", "AI disclosure adds service and purpose", "accessed through its model API and local scripting environment" in t)
chk("V12-15", "2003 cell pending official explanation in 4.3 and unresolved in 4.5",
    "treat the 2003 death cell as pending official explanation" in t and "The 2003 death change remains unresolved." in t and "hard break" not in t)
chk("V12-16", "Table 3 note platform workers not equated with gap amount",
    "not the number of platform workers" in t and "2025 annual report footnote does not quantify" in t)
chk("V12-17", "abstract 156,660 repeated once",
    " ".join(re.search(r"^## Abstract\n(.*?)^Keywords:", t, re.S | re.M).group(1).split()).count("156,660") == 1)

# ---------- Gate B v1.2 -> v1.3 accepted P1-1 and P2 wording ----------
v13_required = [
    "c_hat_t the change recomputed from levels and rounded to two decimals",
    "(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",
    "The 2025 annual report footnote states that platform workers may be counted on a net basis",
    "The 2025 annual report footnote states platform workers may be counted on a net basis across establishments",
    "which the 2025 annual report footnote does not quantify",
    "42.11 percentage points (unrounded values) over 1999 to 2025 and accounts for the 23.21 percentage point difference",
    "treat the 2003 death cell as pending official explanation",
    "The two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133",
    "The two 2002 blank year-on-year cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change)",
    "the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000 (Supplementary Table S1)",
    "maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)",
    "the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%",
    "checks R1 to R4 were pre-specified; checks R5 to R9 were pre-specified in this audit plan and extend an earlier version, as do the six operators and external benchmarks",
    "a log decomposition from unrounded components attributes 0.65 of the 6.04 log percentage points",
]
for i, s in enumerate(v13_required):
    chk(f"V13-REQ-{i:02d}", "v1.3 accepted P1/P2 string: " + s[:46], s in t)
v13_absent = [
    "c_hat_t the change recomputed from levels;",
    "R5 flags the same cell from 0.05 to 0.50)",
    "The 2025 report footnote",
    "which the footnote does not quantify",
    "The platform-worker note appears only in the 2025 and 2026 quarterly reports",
    "over 1999 to 2025 and explains the 23.21",
    "treat the cell as a break pending official explanation",
    "maximum 2.647 around 0.39 per 10,000",
    "the 2003 under-300 change of 10.9% reproduces 0.92% to 1.02% as 10.87%",
    "checks R1 to R9 were pre-specified",
    "a log decomposition attributes 0.65 of the 6.04",
    "appears only in the 2025 and 2026 quarterly reports",
]
for i, s in enumerate(v13_absent):
    chk(f"V13-ABS-{i:02d}", "superseded v1.2 string absent: " + s[:46], s not in t)

import csv as _csv
_panel = list(_csv.DictReader(open(STAGE3.parent / "阶段2-B-韩国工作事故统计测量审计" / "kr_annual_1998_2025_panel.csv", encoding="utf-8")))
_lv = {(r["series_code"], int(r["year"])): float(r["value"]) for r in _panel if not r["series_code"].endswith("_YOY")}
_yy = {(r["series_code"], int(r["year"])): r for r in _panel if r["series_code"].endswith("_YOY")}
chk("V13-A1", "2001 accident fatality rate level is 1.47 per 10,000 (frozen panel)",
    _lv[("FATAL_RATE_10K", 2001)] == 1.47, _lv.get(("FATAL_RATE_10K", 2001)))
chk("V13-A2", "2002 blanks recompute -5.20% and -22.45%",
    _yy[("DEATHS_YOY", 2002)]["yoy_recomputed_from_levels"] == "-5.2"
    and _yy[("FATAL_RATE_YOY", 2002)]["yoy_recomputed_from_levels"] == "-22.45",
    (_yy[("DEATHS_YOY", 2002)]["yoy_recomputed_from_levels"], _yy[("FATAL_RATE_YOY", 2002)]["yoy_recomputed_from_levels"]))
_HALF = {"RATE": 0.005, "LT300_RATE": 0.005, "FATAL_RATE_10K": 0.005, "DEATHS": 0.5, "DISEASE": 0.5}
_best = None
for (code, y), r in _yy.items():
    if r["yoy_flag"] == "no_base_year" or r["yoy_printed"] == "":
        continue
    mc = {"RATE": "RATE", "LT300": "LT300_RATE", "FATAL_RATE": "FATAL_RATE_10K", "DEATHS": "DEATHS", "DISEASE": "DISEASE"}[code[:-4]]
    x0, x1 = _lv[(mc, y - 1)], _lv[(mc, y)]
    rec = float(r["yoy_recomputed_from_levels"])
    lo = 100.0 * ((x1 - _HALF[mc]) / (x0 + _HALF[mc]) - 1.0)
    hi = 100.0 * ((x1 + _HALF[mc]) / (x0 - _HALF[mc]) - 1.0)
    b = 0.05 + max(abs(rec - lo), abs(hi - rec))
    if _best is None or b > _best[0]:
        _best = (b, mc, y)
chk("V13-A3", "max rate admissible bound 2.647 belongs to FATAL_RATE_10K 2024 (0.39 to 0.39)",
    abs(_best[0] - 2.647402597402598) < 1e-6 and _best[1] == "FATAL_RATE_10K" and _best[2] == 2024, _best)
_u3 = json.loads(read(STAGE3 / "upgrade_U3_uncertainty_robustness_JAS.json"))
chk("V13-A4", "R5 grid U3: 0.04 gives 11 discordant cells and 0.05-0.50 gives 1 (DEATHS 2003)",
    _u3["robustness"]["R5_threshold_grid"]["grid"][0]["tolerance_pp"] == 0.04
    and _u3["robustness"]["R5_threshold_grid"]["grid"][0]["discordant"] == 11
    and all(g["discordant"] == 1 for g in _u3["robustness"]["R5_threshold_grid"]["grid"][1:]))
chk("V13-A5", "2003 under-300 0.92 to 1.02 gives +10.87% printed 10.9%",
    round((1.02 / 0.92 - 1.0) * 100.0, 2) == 10.87)
chk("V13-A6", "P1-1 wording keeps 0.0939 value and adds precision definition",
    "0.0939 for the 2003 death cell" in t and "and rounded to two decimals" in t and "0.0939" in t)

# first appearance order in Introduction and Discussion
intro = t[m_i.start():re.search(r"^## 2\. Methods", t, re.M).start()]
disc = t[re.search(r"^## 4\. Discussion", t, re.M).start():m_d.start()]
for name, seg in [("intro", intro), ("disc", disc)]:
    pos = [seg.find(x) for x in ["Xu et al., 2022", "Diop and Kengne, 2024", "Yang et al., 2026"]]
    chk("L-ORD-" + name, f"JAS self-citations appear in Xu -> Diop -> Yang order in {name}",
        all(p >= 0 for p in pos) and pos == sorted(pos), pos)

# ---------- references ----------
m_r = re.search(r"^## References\n(.*?)^## Tables", t, re.S | re.M)
ref_block = m_r.group(1).strip()
refs = [x.strip() for x in ref_block.split("\n\n") if x.strip()]
chk("R-01", "reference count is 20 (16 original + 3 JAS + 1 ILOSTAT)", len(refs) == 20, len(refs))
expected_surnames = ["Choi, E.", "Collie, A.", "Diop, M. L.", "ILOSTAT.", "Jung, S.", "Korea Workers' Compensation and Welfare Service. (2003)",
                     "Korea Workers' Compensation and Welfare Service. (2004)", "Kreshpaj, B.", "Lee, J.", "Ministry of Employment and Labor. (2026a)",
                     "Ministry of Employment and Labor. (2026b)", "Ministry of Employment and Labor. (2026c)",
                     "Ministry of Employment and Labor. (2026d)", "Ministry of Employment and Labor. (2026e)",
                     "Orellana, C.", "Park, H.", "Rhee, K. Y.", "Wangupadcha, P.", "Xu, H.", "Yang, Y."]
chk("R-02", "references in alphabetical order with expected entries",
    all(r.startswith(s) for r, s in zip(refs, expected_surnames)),
    [(i, r[:35]) for i, (r, s) in enumerate(zip(refs, expected_surnames)) if not r.startswith(s)])
jas_keys = {"Xu 2022": "10.1080/02664763.2021.1922615", "Diop 2024": "10.1080/02664763.2023.2179567", "Yang 2026": "10.1080/02664763.2026.2646574"}
for k, doi in jas_keys.items():
    chk("R-JAS-" + k.split()[0], f"JAS self-citation {k} with DOI {doi}", doi in ref_block)
    chk("R-JAS-CITE-" + k.split()[0], f"JAS self-citation {k} cited >= 2 times in body", body.count({
        "Xu 2022": "Xu et al., 2022", "Diop 2024": "Diop and Kengne, 2024", "Yang 2026": "Yang et al., 2026"}[k]) >= 2,
        body.count({"Xu 2022": "Xu et al., 2022", "Diop 2024": "Diop and Kengne, 2024", "Yang 2026": "Yang et al., 2026"}[k]))

cite_tokens = ["Choi et al., 2016", "Collie (2024)", "Diop and Kengne, 2024", "ILOSTAT, 2026", "Jung et al., 2023",
               "Korea Workers' Compensation and Welfare Service, 2003, 2004", "Kreshpaj et al., 2022", "Lee et al., 2026",
               "Ministry of Employment and Labor [MOEL], 2026a", "MOEL, 2026b", "MOEL, 2026c", "MOEL, 2026d", "MOEL, 2026e",
               "Orellana et al., 2021", "Park et al., 2026", "Rhee et al., 2013", "Wangupadcha et al., 2026",
               "Xu et al., 2022", "Yang et al., 2026"]
for i, tok in enumerate(cite_tokens):
    chk(f"R-CITE-{i:02d}", "in-text citation present: " + tok, tok in body)
chk("R-03", "each journal/online reference carries DOI or URL",
    sum(1 for r in refs if "https://" in r) >= 16, sum(1 for r in refs if "https://" in r))
chk("R-04", "v0.6 16 existing references retained (9 journal + 5 MOEL + 2 KWCS)",
    all(k in ref_block for k in ["10.5491/shaw.2013.4.1.63", "10.5807/kjohn.2016.25.1.65", "10.1002/ajim.23448",
                                 "10.1002/ajim.70099", "10.1016/j.shaw.2026.05.002", "10.1136/oemed-2020-107257",
                                 "10.1136/oemed-2021-107856", "10.1136/oemed-2023-109318", "10.1016/j.shaw.2026.07.005",
                                 "idxCd=1514", "seq=17182", "seq=17656", "seq=17920", "idxCd=8102"]))

# ---------- tables figures supplements ----------
chk("T-01", "four tables numbered Table 1 to Table 4", all(f"### Table {i}." in t for i in [1, 2, 3, 4]))
chk("T-02", "Table 1 has six operator rows (R, D, C, B, M, L)", all(f"| {op}:" in t for op in "RDCBML"))
t2_rows = [l for l in lines if l.startswith("| 19") or l.startswith("| 20")]
chk("T-03", "Table 2 retains nine selected years", sum(1 for y in ["| 1998 ", "| 2002 ", "| 2003 ", "| 2010 ", "| 2014 ", "| 2017 ", "| 2018 ", "| 2024 ", "| 2025 "] if y in t) == 9)
chk("T-04", "Table 3 includes rounding interval, break-even, LFS rows",
    all(x in t for x in ["Rounding interval for rate change", "Break-even 2025 insured count", "Injury rate with LFS employment denominator",
                         "Accident fatality rate with LFS denominator"]))
chk("T-05", "Table 4 lists five series", all(x in t for x in ["| Overall injury rate |", "| Rate, <300 workers |", "| Accident fatality rate |", "| Deaths |", "| Disease cases |"]))
chk("T-06", "three figure legends and three embedded figure links",
    all(f"**Figure {i}.**" in t for i in [1, 2, 3]) and t.count("![Figure ") == 3)
fig_files = ["Figure1_Korea_annual_series_breaks.png", "Figure2_Korea_rate_decline_denominator_closure.png", "Figure3_Korea_external_products_rule_steps.png"]
for i, f in enumerate(fig_files):
    chk(f"T-FIG-{i}", "figure exists: " + f, (STAGE3 / "figures" / f).exists() and (STAGE3 / "figures" / f).stat().st_size > 100000)
chk("T-07", "Supplementary Tables S1-S6 all referenced",
    all(f"Supplementary Table S{i}" in t for i in range(1, 7)))

# ---------- numeric consistency with frozen JSON results ----------
u1 = json.loads(read(STAGE3 / "upgrade_U1_framework_JAS.json"))
u2 = json.loads(read(STAGE3 / "upgrade_U2_external_benchmark_JAS.json"))
u3 = json.loads(read(STAGE3 / "upgrade_U3_uncertainty_robustness_JAS.json"))
chk("N-00", "U1/U2/U3 assertion counts 76/66/61 all pass",
    (u1["assertions"]["total"], u1["assertions"]["passed"]) == (76, 76)
    and (u2["assertions"]["total"], u2["assertions"]["passed"]) == (66, 66)
    and (u3["assertions"]["total"], u3["assertions"]["passed"]) == (61, 61))

num_tokens = [
    # U1 operators
    "132 of 133", "7.126", "0.0939", "3.69%", "10.9%", "0.1178", "1.471", "2.647",
    "[3.646%, 3.724%]", "[10.85%, 10.95%]", "1.030531", "1.062271", "0.970121",
    "+3.0531%", "-5.8620%", "-2.9879%", "+3.0075", "-6.0409", "-3.0334", "-0.9914", "1.9914",
    "0.6869%", "22,597,776", "22,754,436", "156,660", "0.69%", "0.6885%", "1.0069325", "0.6511%", "-2.32%",
    "-10.17%", "-5.66%", "+12.50%", "+10.80%", "+13.86%", "-2.69%", "+9.45%",
    "0.9879", "0.3832", "2.577982", "1,376/872", "2.605", "2.5584", "2.6533",
    "2026-12-08", "16 September 2026", "2026-12-09",
    # U2 external benchmarks
    "27 comparison years", "Nineteen of the 27", "0.62 to 2.43", "3.86 and 3.83", "3.861 and 3.832",
    "0.0048", "36.67%", "69.08%", "74.65%", "78.79%", "42.11 percentage points", "4.14 percentage points",
    "6.04", "5.40", "21,559,241", "1,195,195", "0.4975%", "0.5094%", "2.39%", "4.76%",
    "2.882", "3.019", "79.82%", "56.61%", "23.21 percentage points",
    # U3 uncertainty and robustness
    "[-4.44%, -1.50%]", "[-5.06%, 0.00%]", "22,074,560", "151,661", "3.08%", "0.65",
    "[-1.83%, -0.59%]", "[-2.12, -0.30]", "[-2.62, -1.08]", "[-6.57, -5.18]", "[-1.50, -0.10]", "[4.50, 9.54]",
    "[-6.57%, -5.18%]", "1.39 to 1.60",
    "-1.35% to -1.11%", "-27.78%", "+35.42%", "15 windows were negative", "two zero", "10 positive",
    "-1.41%", "-4.33%", "+1.19%", "+3.17%", "+3.82%", "-6.75%", "-3.51%",
    "0.993115", "1.16%", "3.66%", "6.26%", "-12.02%", "-0.30%", "-15.11%", "-1.14%",
    "[-11.76%, -8.55%]", "[-7.48%, -3.81%]", "[10.31%, 14.74%]",
    # reader implications
    "5.38 percentage points", "5.54", "63.20 percentage points", "75.9 times",
]
for i, tok in enumerate(num_tokens):
    chk(f"N-{i:03d}", "numeric token present: " + tok, tok in t)

# cross-check key JSON source values match the printed tokens
chk("N-X01", "U1 R: 133/132/7.1257/0.0939",
    u1["operator_R"]["recomputable_cells"] == 133 and u1["operator_R"]["consistent_cells"] == 132
    and abs(u1["operator_R"]["flag"].get("separation_pp", 7.1256767) - 7.1256767) < 1e-4)
chk("N-X02", "U1 D: +3.0531/-5.8620/-2.9879",
    round(u1["operator_D"]["y2024_2025"]["victim_effect_pct"], 4) == 3.0531
    and round(u1["operator_D"]["y2024_2025"]["denominator_effect_pct"], 4) == -5.8620
    and round(u1["operator_D"]["y2024_2025"]["net_change_pct"], 4) == -2.9879)
chk("N-X03", "U1 C: gap 156660 and g 0.6885",
    u1["operator_C"]["gap_2025_industry"] == 156660 and abs(u1["operator_C"]["g_2025_pct"] - 0.6885) < 0.001)
chk("N-X04", "U1 M: exact ratio 2.577982 and interval [2.5584, 2.6533]",
    abs(u1["operator_M"]["ratio_exact"] - 2.577982) < 1e-5
    and round(u1["operator_M"]["ratio_rounding_lo"], 4) == 2.5584
    and round(u1["operator_M"]["ratio_rounding_hi"], 4) == 2.6533)
chk("N-X05", "U2 ILOSTAT 27/19/8 and max 2.43",
    u2["benchmark1_ilostat_vs_1514"]["comparison_years"] == 27
    and len(u2["benchmark1_ilostat_vs_1514"]["consistent_years"]) == 19
    and len(u2["benchmark1_ilostat_vs_1514"]["mismatch_years"]) == 8
    and abs(u2["benchmark1_ilostat_vs_1514"]["max_abs_mismatch"]["diff_per_100k"]) == 2.43)
chk("N-X06", "U2 LFS coverage 36.67 and 78.79 and rise 42.11",
    round(u2["benchmark2_lfs_denominator"]["coverage_pct"]["1999"], 2) == 36.67
    and round(u2["benchmark2_lfs_denominator"]["coverage_pct"]["2025"], 2) == 78.79
    and round(u2["benchmark2_lfs_denominator"]["coverage_pct"]["2025"] - u2["benchmark2_lfs_denominator"]["coverage_pct"]["1999"], 2) == 42.11)
chk("N-X07", "U3 rounding intervals and break-even",
    u3["uncertainty"]["rounding_intervals"]["injury_rate_change_2024_2025_pct"]["interval"] == [-4.4444, -1.5038]
    and u3["uncertainty"]["rounding_intervals"]["fatal_rate_change_2024_2025_pct"]["interval"] == [-5.0633, 0.0]
    and round(u3["uncertainty"]["breakeven"]["breakeven_2025_insured"]) == 22074560)
chk("N-X08", "U3 R6 windows 15/2/10, range -27.78 to +35.42",
    u3["robustness"]["R6_window_sensitivity"]["RATE"]["negative"] == 15
    and u3["robustness"]["R6_window_sensitivity"]["RATE"]["zero"] == 2
    and u3["robustness"]["R6_window_sensitivity"]["RATE"]["positive"] == 10
    and u3["robustness"]["R6_window_sensitivity"]["RATE"]["min"]["pct"] == -27.78
    and u3["robustness"]["R6_window_sensitivity"]["RATE"]["max"]["pct"] == 35.42)
chk("N-X09", "U3 trend values match Table 4",
    round(u3["uncertainty"]["trend_uncertainty"]["RATE"]["annualized_change_pct"], 2) == -1.21
    and [round(x, 2) for x in u3["uncertainty"]["trend_uncertainty"]["RATE"]["ci95_ols_pct"]] == [-1.83, -0.59]
    and [round(x, 2) for x in u3["uncertainty"]["trend_uncertainty"]["RATE"]["hac_lag3_ci95_pct"]] == [-2.12, -0.30])
chk("N-X10", "U4 reader implications spreads 5.38/5.54/63.20 and ratio 75.9",
    round(u4["reader_implications"]["I1_denominator_specifications"]["overall_spread_pp"], 2) == 5.38
    and round(u4["reader_implications"]["I1_denominator_specifications"]["fatal_spread_pp"], 2) == 5.54
    and round(u4["reader_implications"]["I2_start_year_windows"]["range_pp"], 2) == 63.20
    and round(u4["reader_implications"]["I4_rounding_vs_exact_counts"]["separation_over_bound"], 1) == 75.9)

# ---------- gates log-independent self-checks ----------
chk("G-01", "no 'Key messages' / OEM sections", all(x not in t for x in ["What is already known", "What this study adds", "How this study might affect"]))
chk("G-02", "manuscript does not cite itself or mention gate/review workflow residue",
    all(x not in t for x in ["Gate A", "Gate B", "v0.6", "OEM", "rejection", "R-07", "upgrade_U"]))
chk("G-03", "no personal/institutional affiliation in anonymous main text",
    all(x not in t for x in ["China University of Mining", "School of Safety Engineering", "ORCID", "Xuzhou"]))
chk("G-04", "author-year style only (no numbered bracket citations)",
    len(re.findall(r"\[\d{1,2}(?:,\s*\d{1,2})*\]", body)) == 0)
chk("G-05", "4 tables and 3 figures all referenced in body",
    all(f"Table {i}" in body for i in [1, 2, 3, 4]) and all(f"Figure {i}" in body for i in [1, 2, 3]))

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
res = {
    "unit": "R-07 step 3 v1.3 JAS English upgrade manuscript minor revision check",
    "generated_at": "2026-12-31",
    "manuscript": {"file": MS.name, "bytes": len(raw), "lines": len(lines), "chars_lf": len(t),
                   "sha256": sha(MS), "title": title[2:], "abstract_words": ab_words,
                   "keywords": kws, "body_words": body_words, "reference_count": len(refs),
                   "tables": 4, "figures": 3},
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("status", res["status"], "total", len(checks), "passed", passed, "failed", failed)
print("ms bytes", len(raw), "sha256", sha(MS), "lines", len(lines), "abstract_words", ab_words, "body_words", body_words)
sys.exit(0 if failed == 0 else 1)
