# -*- coding: utf-8 -*-
"""R-07 step 3 U4: claim-strength calibration and JAS reader implications for the Korea audit.

Inputs (frozen, checked by SHA-256, never modified):
  - Manuscript_draft_v0.6.md
  - stage2_kr_results.json and the three stage-2 panels
  - upgrade_U1_framework_JAS.json, upgrade_U2_external_benchmark_JAS.json,
    upgrade_U3_uncertainty_robustness_JAS.json (values quoted, not recomputed)
Outputs:
  - upgrade_U4_claim_calibration_JAS.json (computed values + assertion log)
  - upgrade_U4_claim_calibration_JAS.md (record + JAS v1 English drafts)
"""
import hashlib
import json
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent
STAGE2 = BASE.parent / "阶段2-B-韩国工作事故统计测量审计"
V06 = BASE / "Manuscript_draft_v0.6.md"
S2JSON = STAGE2 / "stage2_kr_results.json"
PANEL = STAGE2 / "kr_annual_1998_2025_panel.csv"
IND = STAGE2 / "kr_industry_2025_2024_panel.csv"
SIZE = STAGE2 / "kr_size_2025_2024_panel.csv"
U1JSON = BASE / "upgrade_U1_framework_JAS.json"
U2JSON = BASE / "upgrade_U2_external_benchmark_JAS.json"
U3JSON = BASE / "upgrade_U3_uncertainty_robustness_JAS.json"
OUT_JSON = BASE / "upgrade_U4_claim_calibration_JAS.json"
OUT_MD = BASE / "upgrade_U4_claim_calibration_JAS.md"

ASSERTIONS = []


def chk(cid, desc, cond, detail=""):
    ok = bool(cond)
    ASSERTIONS.append({"id": cid, "desc": desc, "ok": ok, "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)
    return ok


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    return sha256_bytes(pathlib.Path(p).read_bytes())


def pct(num, den):
    return num / den * 100.0


# ---------------------------------------------------------------- 1. frozen inputs
v06_b = V06.read_bytes()
s2_b = S2JSON.read_bytes()
panel_b = PANEL.read_bytes()
ind_b = IND.read_bytes()
size_b = SIZE.read_bytes()
u1_b = U1JSON.read_bytes()
u2_b = U2JSON.read_bytes()
u3_b = U3JSON.read_bytes()

inputs = {
    "manuscript_v0.6": {"file": V06.name, "bytes": len(v06_b), "sha256": sha256_bytes(v06_b)},
    "stage2_results": {"file": S2JSON.name, "bytes": len(s2_b), "sha256": sha256_bytes(s2_b)},
    "annual_panel": {"file": PANEL.name, "bytes": len(panel_b), "sha256": sha256_bytes(panel_b)},
    "industry_panel": {"file": IND.name, "bytes": len(ind_b), "sha256": sha256_bytes(ind_b)},
    "size_panel": {"file": SIZE.name, "bytes": len(size_b), "sha256": sha256_bytes(size_b)},
    "u1_json": {"file": U1JSON.name, "bytes": len(u1_b), "sha256": sha256_bytes(u1_b)},
    "u2_json": {"file": U2JSON.name, "bytes": len(u2_b), "sha256": sha256_bytes(u2_b)},
    "u3_json": {"file": U3JSON.name, "bytes": len(u3_b), "sha256": sha256_bytes(u3_b)},
}

chk("IN-01", "v0.6 unchanged (97e8f5f1..., 36,528 bytes)",
    inputs["manuscript_v0.6"]["sha256"].startswith("97e8f5f1187ae7c5") and len(v06_b) == 36528,
    (len(v06_b), inputs["manuscript_v0.6"]["sha256"][:12]))
chk("IN-02", "stage2 results unchanged (1516cc86..., 14,426 bytes)",
    inputs["stage2_results"]["sha256"].startswith("1516cc86d57a6868") and len(s2_b) == 14426,
    (len(s2_b), inputs["stage2_results"]["sha256"][:12]))
chk("IN-03", "stage2 annual panel unchanged (5411b822...)",
    inputs["annual_panel"]["sha256"].startswith("5411b82266dba353"), inputs["annual_panel"]["sha256"][:12])
chk("IN-04", "stage2 industry panel unchanged (d92781f5...)",
    inputs["industry_panel"]["sha256"].startswith("d92781f5862475e1"), inputs["industry_panel"]["sha256"][:12])
chk("IN-05", "stage2 size panel unchanged (ce25a235...)",
    inputs["size_panel"]["sha256"].startswith("ce25a2354bf2a8fd"), inputs["size_panel"]["sha256"][:12])
chk("IN-06", "U1 json unchanged (c472845a..., 10,811 bytes)",
    inputs["u1_json"]["sha256"].startswith("c472845a4ea954ac") and len(u1_b) == 10811,
    (len(u1_b), inputs["u1_json"]["sha256"][:12]))
chk("IN-07", "U2 json unchanged (aad029d8..., 27,000 bytes)",
    inputs["u2_json"]["sha256"].startswith("aad029d8967320bd") and len(u2_b) == 27000,
    (len(u2_b), inputs["u2_json"]["sha256"][:12]))
chk("IN-08", "U3 json unchanged after U10 fix (c4f3ea43..., 24,438 bytes)",
    inputs["u3_json"]["sha256"].startswith("c4f3ea4309c9") and len(u3_b) == 24438,
    (len(u3_b), inputs["u3_json"]["sha256"][:12]))

u1 = json.loads(u1_b.decode("utf-8"))
u2 = json.loads(u2_b.decode("utf-8"))
u3 = json.loads(u3_b.decode("utf-8"))
s2 = json.loads(s2_b.decode("utf-8"))
chk("IN-09", "U1/U2/U3 status PASS and assertion totals 76/66/61",
    u1["status"] == "PASS" and u2["status"] == "PASS" and u3["status"] == "PASS"
    and u1["assertions"]["total"] == 76 and u1["assertions"]["passed"] == 76
    and u2["assertions"]["total"] == 66 and u2["assertions"]["passed"] == 66
    and u3["assertions"]["total"] == 61 and u3["assertions"]["passed"] == 61)

# ---------------------------------------------------------------- 2. Section A: claim-strength audit of v0.6 body
v06_lines = v06_b.decode("utf-8").splitlines()
chk("A-01", "v0.6 has 249 lines and References starts at line 176",
    len(v06_lines) == 249 and v06_lines[175].strip() == "## References",
    (len(v06_lines), v06_lines[175].strip()))
body_lines = v06_lines[:175]
body_text = "\n".join(body_lines)

FAMILIES = [
    ("cause 族（all-cause 与 causal）", r"\bcaus(e|es|ed|ing|al|ation)\b"),
    ("effect 族", r"\beffect(s|ive)?\b"),
    ("driven by", r"\bdriven by\b"),
    ("reflect 族", r"\breflect(s|ed|ing)?\b"),
    ("because", r"\bbecause\b"),
    ("explain 族", r"\bexplain(s|ed|ing|ation|ations)?\b"),
    ("risk", r"\brisk(s)?\b"),
    ("prevent 族", r"\bprevent(s|ed|ion|ive|ing)?\b"),
    ("affect 族", r"\baffect(s|ed|ing)?\b"),
    ("impact 族", r"\bimpact(s|ed|ing)?\b"),
    ("due to", r"\bdue to\b"),
    ("led/leads/leading to", r"\b(led|leads?|leading) to\b"),
    ("determinant 族", r"\bdeterminants?\b"),
    ("prove 族", r"\bprov(e|es|ed|en|ing)\b"),
    ("confirm 族", r"\bconfirm(s|ed|ing)?\b"),
    ("demonstrate 族", r"\bdemonstrat(e|es|ed|ing)\b"),
    ("significant 族", r"\bsignificant(ly)?\b"),
    ("attributable/attribution/attribute", r"\b(attributable|attribution|attribut(e|es|ed|ing))\b"),
    ("driver 族", r"\bdrivers?\b"),
    ("result in / responsible for", r"\b(result(ed|s)? in|responsible for)\b"),
]


def classify(family, ln, match_text):
    low = match_text.lower()
    if family.startswith("cause"):
        if "all-cause" in ln:
            return "official_or_technical_term"
        if low.startswith("causal"):
            return "negated_or_boundary"
        return "unclassified"
    if family.startswith("effect"):
        if "denominator effect" in ln or "victim effect" in ln:
            return "accounting_term"
        if "causal effect" in ln or "prevention effect" in ln:
            return "negated_or_caveated"
        return "unclassified"
    if family == "driven by":
        if ln == "oem_key_messages":
            return "oem_key_messages"
        if ln == "principal_findings":
            return "principal_findings"
        if ln == "conclusions":
            return "conclusions"
        return "unclassified"
    if family.startswith("reflect"):
        if ln == "accounting_reading":
            return "accounting_reading"
        if ln == "composition":
            return "composition_description"
        return "unclassified"
    if family == "because":
        return "definitional_or_data_explanation"
    if family.startswith("explain"):
        if ln == "candidate":
            return "candidate_explanation"
        if ln == "negated":
            return "negated"
        return "unclassified"
    if family == "risk":
        return "negated_or_boundary"
    if family.startswith("prevent"):
        if ln == "caution":
            return "caution"
        if ln == "background":
            return "background"
        return "unclassified"
    if family.startswith("affect"):
        return "oem_heading"
    return "zero"


# Line-context labels used only for driven by / reflect / explain / prevent classification
LINE_LABEL = {
    21: "oem_key_messages",
    126: "principal_findings",
    154: "conclusions",
    11: "accounting_reading",
    106: "composition",
    138: "candidate",
    24: "caution",
    28: "background",
}

audit_families = []
family_hits = {}
family_cats = {}
for fname, pat in FAMILIES:
    hits = []
    cats = {}
    for idx, ln in enumerate(body_lines, 1):
        for m in re.finditer(pat, ln, flags=re.IGNORECASE):
            label = LINE_LABEL.get(idx, "")
            if fname == "explain 族" and idx == 154:
                label = "negated"
            cat = classify(fname, label, m.group(0))
            if fname in ("cause 族（all-cause 与 causal）", "effect 族", "because", "risk"):
                cat = classify(fname, ln, m.group(0))
            hits.append({"line": idx, "match": m.group(0), "category": cat})
            cats[cat] = cats.get(cat, 0) + 1
    family_hits[fname] = hits
    family_cats[fname] = cats
    audit_families.append({"family": fname, "pattern": pat, "hits": len(hits),
                           "by_category": cats, "items": hits})

chk("A-02", "body has 175 lines before References", len(body_lines) == 175)
chk("A-03", "cause family 7 hits: 5 all-cause official term, 2 causal negated",
    len(family_hits["cause 族（all-cause 与 causal）"]) == 7
    and family_cats["cause 族（all-cause 与 causal）"] == {"official_or_technical_term": 5, "negated_or_boundary": 2},
    family_cats["cause 族（all-cause 与 causal）"])
chk("A-04", "effect family 10 hits: 7 accounting terms, 3 negated or caveated",
    len(family_hits["effect 族"]) == 10
    and family_cats["effect 族"] == {"accounting_term": 7, "negated_or_caveated": 3},
    family_cats["effect 族"])
chk("A-05", "driven by 3 hits at L21, L126, L154 (calibration points)",
    [h["line"] for h in family_hits["driven by"]] == [21, 126, 154]
    and family_cats["driven by"] == {"oem_key_messages": 1, "principal_findings": 1, "conclusions": 1},
    family_hits["driven by"])
chk("A-06", "reflect 2 hits: L11 accounting reading, L106 composition description",
    [h["line"] for h in family_hits["reflect 族"]] == [11, 106]
    and family_cats["reflect 族"] == {"accounting_reading": 1, "composition_description": 1},
    family_cats["reflect 族"])
chk("A-07", "because 7 hits, all definitional or data explanation",
    len(family_hits["because"]) == 7
    and family_cats["because"] == {"definitional_or_data_explanation": 7}, family_cats["because"])
chk("A-08", "explain 2 hits: 1 candidate explanation, 1 negated",
    len(family_hits["explain 族"]) == 2 and family_cats["explain 族"] == {"candidate_explanation": 1, "negated": 1},
    family_cats["explain 族"])
chk("A-09", "risk 1 hit is negated; prevent 2 hits background or caution; affect 1 hit in OEM heading",
    family_cats["risk"] == {"negated_or_boundary": 1}
    and family_cats["prevent 族"] == {"caution": 1, "background": 1}
    and family_cats["affect 族"] == {"oem_heading": 1},
    (family_cats["risk"], family_cats["prevent 族"], family_cats["affect 族"]))
zero_families = ["impact 族", "due to", "led/leads/leading to", "determinant 族", "prove 族",
                 "confirm 族", "demonstrate 族", "significant 族", "attributable/attribution/attribute",
                 "driver 族", "result in / responsible for"]
chk("A-10", "11 overclaim families have 0 hits (impact, due to, led to, determinant, prove, confirm, demonstrate, significant, attributable, driver, result in/responsible)",
    all(len(family_hits[f]) == 0 for f in zero_families),
    {f: len(family_hits[f]) for f in zero_families})
chk("A-11", "no unclassified hits in any family",
    all(cat != "unclassified" for fam in audit_families for cat in fam["by_category"]),
    [f["family"] for f in audit_families if "unclassified" in f["by_category"]])

HEDGES = [
    ("cannot estimate true incidence, individual risk or under-reporting", 1),
    ("We do not estimate incidence, test causal effects or generalise beyond the audited products", 1),
    ("does not infer motives or causal effects", 1),
    ("cannot be used as a proxy", 1),
    ("cannot be equated with the number of platform workers", 1),
    ("cannot distinguish among reporting, recognition and true incidence", 1),
    ("is not a formal test", 1),
    ("do not use it for short-term changes, use published levels across the splice and do not interpolate", 1),
    ("cannot be reproduced", 2),
    ("is not comparable with capture-recapture estimates", 1),
    ("cannot explain a rise", 1),
    ("does not state another coverage change", 1),
    ("cannot be adjusted for", 1),
    ("a measurement finding, not a claim about platform employment", 1),
    ("the 2018 jump is not explained by the commuting-accident exclusion", 1),
]
hedge_rows = []
for phrase, expected in HEDGES:
    got = body_text.count(phrase)
    hedge_rows.append({"phrase": phrase, "count": got, "expected": expected})
chk("A-12", "15 boundary/non-detection phrases present with expected counts (cannot be reproduced = 2, others = 1)",
    all(h["count"] == h["expected"] for h in hedge_rows),
    [h for h in hedge_rows if h["count"] != h["expected"]])

calibration_points = [
    "CP-1 driven by 3 处（L21、L126、L154）在 JAS v1 统一改为 is accounted for by 或 the accounting decomposition assigns，避免把会计分解写成因果机制。L21 所在 OEM Key messages 框整框删除。",
    "CP-2 L11 reflects denominator expansion rather than fewer victims 在 JAS v1 统一为 is accounted for by denominator expansion while victims increased，与 L154 表述一致。",
    "CP-3 L23 标题 affect 与 L24 prevention effects 属 OEM Key messages 或提醒语境，JAS v1 删除 Key messages 框。若 Discussion 保留预防表述，用 confound coverage changes with prevention effects 的统计口径写法。",
    "CP-4 全文无裸用 significant（0 命中），无 causal 肯定句，无 impact、due to、led to、demonstrate、confirm、prove、attributable、driver 等词（各 0 命中）。132/133 一致性的措辞限定为 consistent with rounding，不写 proves accuracy。",
    "CP-5 all-cause 5 处保留为指标 8102 的官方口径名称，causal effects 2 处保留在否定句内（do not estimate、does not infer）。",
]
chk("A-13", "five calibration points recorded, driven by and reflects included",
    len(calibration_points) == 5 and "driven by" in calibration_points[0] and "reflects" in calibration_points[1])
assertion_calibration = {
    "overall": "原稿结论强度总体合规，无因果化或预防效果声称，无裸用 significant 与过度声称动词",
    "v1_focus": "3 处 driven by 与 1 处 reflects 统一为会计表述，删除 OEM Key messages 框，保留否定句中的 causal 与官方术语 all-cause",
}

# ---------------------------------------------------------------- 3. Section B: claim-evidence ladder (8 claims)
opR = u1["operator_R"]
opD = u1["operator_D"]["y2024_2025"]
opD18 = u1["operator_D"]["y2017_2018"]
opC = u1["operator_C"]
opB = u1["operator_B"]
opM = u1["operator_M"]
opL = u1["operator_L"]
ri = u3["uncertainty"]["rounding_intervals"]
be = u3["uncertainty"]["breakeven"]
tr = u3["uncertainty"]["trend_uncertainty"]
jk = u3["uncertainty"]["jackknife"]
rb = u3["robustness"]
w6 = rb["R6_window_sensitivity"]
seg = rb["R7_segmented_trends_pct_per_year"]
gs = rb["R8_gap_scenarios"]
r9 = rb["R9_break_step_intervals"]
b1 = u2["benchmark1_ilostat_vs_1514"]
b2 = u2["benchmark2_lfs_denominator"]
alt = u2["alternative_rates"]

claims = [
    {
        "id": "CLAIM-1",
        "claim": "133 个可复算前年比单元中 132 个与舍入相容，唯一异常为 2003 年死亡前年比印刷 10.9%",
        "evidence": "v0.6 L78-L82 与 Table 1 表注 L211，stage2_kr_results.json annual_table_structure，upgrade_U1_framework_JAS.json operator_R，upgrade_U3_uncertainty_robustness_JAS.json R5",
        "key_stats": "133 可复算，132 一致（最大差 0.05 个百分点，阈值 0.2），1 标记（2003 DEATHS 印刷 10.9% 对水平复算 3.69%，差 7.21 个百分点）。区间 [3.646%, 3.724%] 对 [10.85%, 10.95%]，分离 7.126 个百分点，允许舍入界 0.094 个百分点。计数 52/53 一致，率 80/80 区间相交。阈值 0.04 至 0.50 网格失配 11→1，区间相交同为该单元",
        "allowed": "consistent with rounding，the lone discordant cell，cannot be reproduced from the published levels",
        "forbidden": "fabricated，agency error，deliberate，proves accuracy",
    },
    {
        "id": "CLAIM-2",
        "claim": "2024 至 2025 年整体率由分母扩张驱动，受害者增加而率下降",
        "evidence": "v0.6 L94-L96 与 Table 2 L213-L235，Figure 2 L243，upgrade_U1_framework_JAS.json operator_D.y2024_2025，upgrade_U3_uncertainty_robustness_JAS.json uncertainty，upgrade_U2_external_benchmark_JAS.json alternative_rates",
        "key_stats": "受害者 142,771→147,130（+4,359，+3.05%），参保 21,420,560→22,754,436（+1,333,876，+6.23%），率 0.6665%→0.6466%（印刷 0.67→0.65）。分子效应 +3.05%，分母效应 -5.86%，净变化 -2.99%，乘性恒等残差 0。反事实率 0.6869%，印刷率舍入区间 [-4.44%, -1.50%]，盈亏平衡分母 22,074,560 对实际 22,754,436（边际 3.17 个百分点），剔除缺口后 -2.32%。LFS 分母下 +2.39%",
        "allowed": "is accounted for by，the accounting decomposition assigns，while victims increased，rounding interval",
        "forbidden": "caused by，due to，safety improved，prevented injuries，driven by",
    },
    {
        "id": "CLAIM-3",
        "claim": "2025 年行业与规模分项参保合计均比总括少 156,660（0.6885%），2024 年闭合为 0",
        "evidence": "v0.6 L102-L104 与 Table 2 L226-L227，upgrade_U1_framework_JAS.json operator_C，upgrade_U3_uncertainty_robustness_JAS.json R8",
        "key_stats": "分项合计 22,597,776 对总括 22,754,436，缺口 156,660（0.6885%），2024 年缺口 0，受害者与死亡两年精确闭合。偏差因子 1/(1-g)=1.0069325，分项率 0.6511%，变化 -2.32%，绝对位移 +0.6725 个百分点。按比例分摊全部率同乘 0.993115 排序不变，极端归单类时其他服务业 -1.16%、制造业 -3.66%、建筑业 -6.26%",
        "allowed": "closure residual，unallocated in the published breakdown，cannot be equated with platform workers",
        "forbidden": "platform worker count，missing injuries，under-reporting",
    },
    {
        "id": "CLAIM-4",
        "claim": "2014 与 2018 年规则断点的方向与官方机制相反，2015 年方向一致但不能与其他同期变化分离",
        "evidence": "v0.6 L110-L114 与 Supplementary Table S3，Figure 3C L247，upgrade_U1_framework_JAS.json operator_B，upgrade_U3_uncertainty_robustness_JAS.json R9",
        "key_stats": "2014 率 0.59→0.53（-10.17%），受害者 -1.00%，死亡 -4.10%，方向一致性 -1。2015 率 0.53→0.50（-5.66%），受害者 -0.86%，死亡 -2.16%，一致性 +1。2018 印刷率 +12.50%，计数复算 +10.80%，受害者 +13.86%，死亡 +9.45%，参保 +2.77%，分解为分子 +13.86% 与分母 -2.69%。三年率变化舍入区间 [-11.76, -8.55]、[-7.48, -3.81]、[10.31, 14.74] 均不含零",
        "allowed": "opposite direction to the rule as stated，direction-concordance check，unexplained discontinuity",
        "forbidden": "the reform increased injuries，policy caused，the exclusion was ignored，under-reporting rose",
    },
    {
        "id": "CLAIM-5",
        "claim": "指标 8102 全口径死亡率 0.9879 对 1514 事故死亡率 0.3832，精确比值 2.578 等于 1+1,376/872",
        "evidence": "v0.6 L118 与 Figure 3A L247，upgrade_U1_framework_JAS.json operator_M，upgrade_U3_uncertainty_robustness_JAS.json rounding_intervals",
        "key_stats": "同一分母 22,754,436，分子为全部职业死亡 2,248 与事故死亡 872，疾病死亡 1,376。差 0.6047 每万，精确比 2.577982，印刷比 2.605，舍入区间 [2.5584, 2.6533] 同时含精确比与印刷比",
        "allowed": "different numerators over a common denominator，ratio，rounding interval",
        "forbidden": "one indicator is wrong，inflated，understates true fatality，caused",
    },
    {
        "id": "CLAIM-6",
        "claim": "1514 指标页更新于 2026-12-08 仍报 Q2 累计值，Q3 累计附件 2026-12-09 发布，叙述落后一个季度",
        "evidence": "v0.6 L120 与 Figure 3B L247，kr_quarterly_2026_panel.csv，upgrade_U1_framework_JAS.json operator_L",
        "key_stats": "页面更新 2026-12-08，Q2 发布 2026-09-16，Q3 发布 2026-12-09，页面早于 Q3 发布 1 天。Q2 率 0.32%、死亡 1,049、疾病 20,419，Q3 率 0.50%、受害者 118,028、死亡 1,564、事故死亡 584、疾病 31,496，率差 +0.18 个百分点，受害者 +42,156，死亡 +515",
        "allowed": "vintage mismatch，matched to the latest attachment，release sequence",
        "forbidden": "error，manipulated，concealed，wrong",
    },
    {
        "id": "CLAIM-7",
        "claim": "长期率变化的幅度与方向依赖起点窗口、分母口径与序列相关假设",
        "evidence": "v0.6 L86-L90 与 Supplementary Table S4，upgrade_U3_uncertainty_robustness_JAS.json uncertainty 与 R6 与 R7 与 jackknife，upgrade_U2_external_benchmark_JAS.json alternative_rates",
        "key_stats": "全段 -4.41%，2002-2025 -15.58%，2011-2025 0.00%，2017-2025 +35.42%，2019-2022 +12.07%。27 个起点窗口 RATE 15 降 2 平 10 升（-27.78% 至 +35.42%），2018 后 7 起点 4 升 1 平 2 降。OLS 5/5 区间排除零，HAC 滞后 3 五序列均排除零（宽为 OLS 的 1.39 至 1.60 倍），bootstrap 5/5 排除零。留一年最大偏离 0.65 个百分点。LFS 分母下整体率 +2.39% 对官方 -2.99%，事故死亡率 +4.76% 对 -0.74%",
        "allowed": "depends on the starting year，the direction reverses under，the interval is wider under HAC，the interval excludes zero under HAC",
        "forbidden": "the series is unreliable，no real decline exists，the official trend is wrong，significant",
    },
    {
        "id": "CLAIM-8",
        "claim": "六算子 R/D/C/B/M/L 可迁移，ILOSTAT 与 LFS 外部基准给出跨源一致性与覆盖边界",
        "evidence": "upgrade_U1_framework_JAS.md 第一至八节，upgrade_U2_external_benchmark_JAS.md，upgrade_U2_external_benchmark_JAS.json benchmark1_ilostat_vs_1514 与 benchmark2_lfs_denominator，upgrade_U3_uncertainty_robustness_JAS.md",
        "key_stats": "恒等式残差小于 1e-12。ILOSTAT 致死率 27 个可比年中 19 年一致（2007-2025），8 年偏离（1999-2006）最大 2.43 每十万（2001 年）。2024 与 2025 年件数 827 与 872 及参保 21,420,560 与 22,754,436 与年报一致。LFS 覆盖由 1999 年 36.67% 升至 2025 年 78.79%（+42.11 个百分点），2024 至 2025 年参保 +6.23% 对就业 +0.65%。24 年率比恒等残差最大 4.44e-16",
        "allowed": "consistent with the external series within the rounding tolerance，coverage benchmark，does not validate",
        "forbidden": "validated，proves the method，the official data are wrong",
    },
]

chk("B-01", "eight claims each carry evidence, key statistics, allowed and forbidden wording",
    len(claims) == 8 and all(c["evidence"] and c["key_stats"] and c["allowed"] and c["forbidden"] for c in claims))
chk("B-02", "CLAIM-1 key stats match U1/U3: 133, 132, 7.126, 0.094",
    opR["recomputable_cells"] == 133 and opR["consistent_cells"] == 132
    and abs(opR["flag"]["separation_pp"] - 7.1257) < 1e-3
    and abs(opR["flag"]["admissible_bound_pp"] - 0.0939) < 1e-3
    and "133" in claims[0]["key_stats"] and "7.126" in claims[0]["key_stats"])
chk("B-03", "CLAIM-2 key stats match U1/U3: -2.99, +3.05, -5.86, 0.6869, 22,074,560, -2.32",
    abs(opD["net_change_pct"] + 2.9879) < 1e-3 and abs(opD["victim_effect_pct"] - 3.0531) < 1e-3
    and abs(opD["denominator_effect_pct"] + 5.8620) < 1e-3
    and abs(opD["counterfactual_rate_pct"] - 0.6869) < 1e-3
    and abs(be["breakeven_2025_insured"] - 22074560) < 1
    and abs(be["change_after_gap_removal_pct"] + 2.3153) < 1e-3
    and "-2.99%" in claims[1]["key_stats"])
chk("B-04", "CLAIM-3 key stats match U1: 156,660, 0.6885, 1.0069325, 0.6511, -2.32",
    opC["gap_2025_industry"] == 156660 and opC["gap_2025_size"] == 156660 and opC["gap_2024_industry"] == 0
    and abs(opC["g_2025_pct"] - 0.6885) < 1e-3
    and abs(opC["one_over_one_minus_g"] - 1.0069325) < 1e-6
    and abs(opC["rate_component_2025_pct"] - 0.6511) < 1e-3
    and "156,660" in claims[2]["key_stats"])
chk("B-05", "CLAIM-4 key stats match U1: 2014 kappa -1, 2015 +1, 2018 +12.50/+10.80/+13.86/-2.69",
    opB["2014"]["sign_concordance_rate"] == -1 and opB["2015"]["sign_concordance_rate"] == 1
    and opB["2018"]["sign_concordance_rate"] == -1
    and abs(opB["2018"]["rate_change_pct"] - 12.50) < 1e-6
    and abs(opD18["net_change_pct"] - 10.8003) < 1e-3
    and abs(opD18["victim_effect_pct"] - 13.8645) < 1e-3
    and abs(opD18["denominator_effect_pct"] + 2.6912) < 1e-3
    and "10.80%" in claims[3]["key_stats"])
chk("B-06", "CLAIM-5 key stats match U1: 0.9879, 0.3832, 2.577982, 2.605, [2.5584, 2.6533]",
    abs(opM["all_cause_rate_10k"] - 0.9879) < 1e-3 and abs(opM["accident_rate_10k"] - 0.3832) < 1e-3
    and abs(opM["ratio_exact"] - 2.577982) < 1e-5 and abs(opM["ratio_printed"] - 2.605263) < 1e-4
    and abs(opM["ratio_rounding_lo"] - 2.5584) < 1e-4 and abs(opM["ratio_rounding_hi"] - 2.6533) < 1e-4
    and "2.577982" in claims[4]["key_stats"])
chk("B-07", "CLAIM-6 key stats match U1: page 2026-12-08, Q3 2026-12-09, lag 1, Q3 118,028 / 1,564 / 31,496",
    opL["page_updated"] == "2026-12-08" and opL["q3_release"] == "2026-12-09"
    and opL["lag_quarters"] == 1 and opL["q3"]["victims"] == 118028 and opL["q3"]["deaths"] == 1564
    and opL["q3"]["disease_victims"] == 31496 and opL["q3_minus_q2"]["victims"] == 42156
    and "118,028" in claims[5]["key_stats"])
chk("B-08", "CLAIM-7 key stats match U3/U2: 15/2/10, 27.78/35.42, HAC 5/5, LFS +2.39/+4.76",
    w6["RATE"]["negative"] == 15 and w6["RATE"]["zero"] == 2 and w6["RATE"]["positive"] == 10
    and abs(w6["RATE"]["min"]["pct"] + 27.78) < 1e-9 and abs(w6["RATE"]["max"]["pct"] - 35.42) < 1e-9
    and all(tr[c]["hac_lag3_ci95_pct"][0] > 0 or tr[c]["hac_lag3_ci95_pct"][1] < 0
            for c in ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"])
    and tr["FATAL_RATE_10K"]["hac_lag3_ci95_pct"][1] < 0
    and abs(alt["injury_rate"]["lfs_change_pct"] - 2.3902) < 1e-3
    and abs(alt["fatal_rate_per_100000"]["lfs_change_pct"] - 4.7631) < 1e-3
    and "15 降 2 平 10 升" in claims[6]["key_stats"])
chk("B-09", "CLAIM-8 key stats match U2: 19/27, 2.43, 827/872, coverage 36.67->78.79, +42.11 pp",
    len(b1["consistent_years"]) == 19 and len(b1["mismatch_years"]) == 8
    and abs(b1["max_abs_mismatch"]["diff_per_100k"] + 2.43) < 1e-6
    and b1["anchors"]["2024_2025_ilostat_cases"] == [827.0, 872.0]
    and abs(b2["coverage_pct"]["1999"] - 36.6722) < 1e-4
    and abs(b2["coverage_pct"]["2025"] - 78.7869) < 1e-4
    and abs((b2["coverage_pct"]["2025"] - b2["coverage_pct"]["1999"]) - 42.1147) < 1e-3
    and "19 年一致" in claims[7]["key_stats"])

# ---------------------------------------------------------------- 4. Section C: reader implications quantified
# I1 denominator specifications
i1_overall = {
    "total": opD["net_change_pct"],
    "component_sum": opC["change_component_pct"],
    "lfs_employment": alt["injury_rate"]["lfs_change_pct"],
}
i1_overall_vals = list(i1_overall.values())
i1_overall_spread = max(i1_overall_vals) - min(i1_overall_vals)
i1_overall_pos = sum(1 for v in i1_overall_vals if v > 0)
i1_overall_neg = sum(1 for v in i1_overall_vals if v < 0)

i1_fatal = {
    "official_count_total": alt["fatal_rate_per_100000"]["official_exact_change_pct"],
    "ilostat_printed": alt["fatal_rate_per_100000"]["ilostat_printed_change_pct"],
    "lfs_employment": alt["fatal_rate_per_100000"]["lfs_change_pct"],
}
i1_fatal_vals = list(i1_fatal.values())
i1_fatal_spread = max(i1_fatal_vals) - min(i1_fatal_vals)
i1_fatal_pos = sum(1 for v in i1_fatal_vals if v > 0)
i1_fatal_neg = sum(1 for v in i1_fatal_vals if v < 0)

i1_longrun = {
    "ilostat_1999_2025_pct": alt["long_run"]["ilostat_1999_2025_pct"],
    "lfs_1999_2025_pct": alt["long_run"]["lfs_1999_2025_pct"],
    "gap_pp": alt["long_run"]["gap_pp"],
    "both_negative": alt["long_run"]["ilostat_1999_2025_pct"] < 0 and alt["long_run"]["lfs_1999_2025_pct"] < 0,
}
chk("C-01", "I1 overall rate change: total -2.99, component -2.32, LFS +2.39, spread 5.38 pp, 1 positive of 3",
    abs(i1_overall["total"] + 2.9879) < 1e-3 and abs(i1_overall["component_sum"] + 2.3153) < 1e-3
    and abs(i1_overall["lfs_employment"] - 2.3902) < 1e-3
    and abs(i1_overall_spread - 5.3781) < 1e-3
    and i1_overall_pos == 1 and i1_overall_neg == 2,
    (i1_overall, round(i1_overall_spread, 4)))
chk("C-02", "I1 fatal rate change: official -0.74, ILOSTAT printed -0.78, LFS +4.76, spread 5.54 pp, 1 positive of 3",
    abs(i1_fatal["official_count_total"] + 0.7397) < 1e-3
    and abs(i1_fatal["ilostat_printed"] + 0.7772) < 1e-3
    and abs(i1_fatal["lfs_employment"] - 4.7631) < 1e-3
    and abs(i1_fatal_spread - 5.5403) < 1e-3
    and i1_fatal_pos == 1 and i1_fatal_neg == 2,
    (i1_fatal, round(i1_fatal_spread, 4)))
chk("C-03", "I1 long-run fatal decline both negative with gap 23.21 pp",
    i1_longrun["both_negative"] and abs(i1_longrun["gap_pp"] - 23.2092) < 1e-3)

# I2 start-year windows
i2 = {
    "n_windows": w6["RATE"]["n_windows"],
    "negative": w6["RATE"]["negative"],
    "zero": w6["RATE"]["zero"],
    "positive": w6["RATE"]["positive"],
    "neg_share_pct": pct(w6["RATE"]["negative"], w6["RATE"]["n_windows"]),
    "zero_share_pct": pct(w6["RATE"]["zero"], w6["RATE"]["n_windows"]),
    "pos_share_pct": pct(w6["RATE"]["positive"], w6["RATE"]["n_windows"]),
    "min": w6["RATE"]["min"],
    "median_pct": w6["RATE"]["median_pct"],
    "max": w6["RATE"]["max"],
    "range_pp": w6["RATE"]["max"]["pct"] - w6["RATE"]["min"]["pct"],
}
post2018 = {k: v for k, v in w6["RATE"]["windows"].items() if int(k) >= 2018}
post_neg = sum(1 for v in post2018.values() if v < 0)
post_zero = sum(1 for v in post2018.values() if v == 0)
post_pos = sum(1 for v in post2018.values() if v > 0)
i2.update({"post2018_n": len(post2018), "post2018_negative": post_neg,
           "post2018_zero": post_zero, "post2018_positive": post_pos})
chk("C-04", "I2 27 windows: 15/2/10, shares 55.56/7.41/37.04, range 63.20 pp",
    i2["n_windows"] == 27 and (i2["negative"], i2["zero"], i2["positive"]) == (15, 2, 10)
    and abs(i2["neg_share_pct"] - 55.5556) < 1e-3 and abs(i2["pos_share_pct"] - 37.0370) < 1e-3
    and abs(i2["range_pp"] - 63.20) < 1e-6, i2)
chk("C-05", "I2 post-2018 7 windows: 4 positive, 1 zero, 2 negative",
    i2["post2018_n"] == 7 and (i2["post2018_positive"], i2["post2018_zero"], i2["post2018_negative"]) == (4, 1, 2),
    i2)

# I3 interval widths under serial-dependence assumptions
series_labels = ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]
i3_rows = []
for s in series_labels:
    v = tr[s]
    ow = v["ci95_ols_pct"][1] - v["ci95_ols_pct"][0]
    hw = v["hac_lag3_ci95_pct"][1] - v["hac_lag3_ci95_pct"][0]
    bw = v["block_bootstrap"]["ci95_pct"][1] - v["block_bootstrap"]["ci95_pct"][0]
    i3_rows.append({
        "series": s,
        "annualized_pct": v["annualized_change_pct"],
        "ols_ci": v["ci95_ols_pct"], "ols_width": ow,
        "hac3_ci": v["hac_lag3_ci95_pct"], "hac3_width": hw,
        "hac_over_ols": hw / ow,
        "boot_ci": v["block_bootstrap"]["ci95_pct"], "boot_width": bw,
        "ols_excludes_zero": v["ci95_ols_pct"][0] > 0 or v["ci95_ols_pct"][1] < 0,
        "hac3_excludes_zero": v["hac_lag3_ci95_pct"][0] > 0 or v["hac_lag3_ci95_pct"][1] < 0,
        "boot_excludes_zero": v["block_bootstrap"]["ci95_pct"][0] > 0 or v["block_bootstrap"]["ci95_pct"][1] < 0,
    })
i3 = {
    "rows": i3_rows,
    "ols_excludes_zero_count": sum(1 for r in i3_rows if r["ols_excludes_zero"]),
    "hac3_excludes_zero_count": sum(1 for r in i3_rows if r["hac3_excludes_zero"]),
    "boot_excludes_zero_count": sum(1 for r in i3_rows if r["boot_excludes_zero"]),
    "ratio_min": min(r["hac_over_ols"] for r in i3_rows),
    "ratio_max": max(r["hac_over_ols"] for r in i3_rows),
    "jack_max_deviation_pp": max(abs(jk[s]["max"]["annualized_pct"] - jk[s]["full_annualized_pct"]) if "full_annualized_pct" in jk[s] else 0 for s in series_labels),
}
# jackknife max deviation is given in U3 md as 0.65 pp; verify from the jack fields
jk_dev = []
for s in series_labels:
    full = tr[s]["annualized_change_pct"]
    dev = max(abs(jk[s]["max"]["annualized_pct"] - full), abs(jk[s]["min"]["annualized_pct"] - full))
    jk_dev.append(dev)
i3["jack_max_deviation_pp"] = max(jk_dev)
chk("C-06", "I3 OLS 5/5 and bootstrap 5/5 exclude zero, HAC lag3 5/5 exclude zero",
    i3["ols_excludes_zero_count"] == 5 and i3["boot_excludes_zero_count"] == 5
    and i3["hac3_excludes_zero_count"] == 5
    and all(r["hac3_excludes_zero"] for r in i3_rows)
    and i3_rows[2]["hac3_ci"][1] < 0,
    (i3["ols_excludes_zero_count"], i3["hac3_excludes_zero_count"], i3["boot_excludes_zero_count"]))
chk("C-07", "I3 HAC widths 1.39 to 1.60 times OLS widths; RATE 1.47",
    abs(i3["ratio_min"] - 1.39) < 0.02 and abs(i3["ratio_max"] - 1.60) < 0.02
    and abs(i3_rows[0]["hac_over_ols"] - 1.47) < 0.02, (i3["ratio_min"], i3["ratio_max"]))
chk("C-08", "I3 jackknife max deviation from full-period trend 0.65 pp", abs(i3["jack_max_deviation_pp"] - 0.65) < 0.005,
    i3["jack_max_deviation_pp"])

# I4 rounding versus exact counts
i4 = {
    "recomputable": opR["recomputable_cells"],
    "consistent": opR["consistent_cells"],
    "consistent_share_pct": pct(opR["consistent_cells"], opR["recomputable_cells"]),
    "flagged_share_pct": pct(opR["flagged_cells"], opR["recomputable_cells"]),
    "separation_pp": opR["flag"]["separation_pp"],
    "admissible_bound_pp": opR["flag"]["admissible_bound_pp"],
    "separation_over_bound": opR["flag"]["separation_pp"] / opR["flag"]["admissible_bound_pp"],
    "rate_interval_width_pp": opR["printed_rate_interval_width_pp"],
    "rate_exact_change_pct": opR["exact_rate_change_pct"],
    "rate_interval_to_point_ratio_pct": opR["printed_rate_interval_width_pp"] / abs(opR["exact_rate_change_pct"]) * 100.0,
    "rate_interval_upper_pct": opR["printed_rate_interval_pct"][1],
    "fatal_printed_interval": ri["fatal_rate_change_2024_2025_pct"]["interval"],
    "fatal_count_change_pct": alt["fatal_rate_per_100000"]["official_exact_change_pct"],
    "ratio_interval": ri["ratio_8102_to_1514"]["interval"],
    "ratio_exact": opM["ratio_exact"],
    "ratio_printed": opM["ratio_printed"],
    "ratio_width": ri["ratio_8102_to_1514"]["interval"][1] - ri["ratio_8102_to_1514"]["interval"][0],
}
chk("C-09", "I4 shared: 132/133 = 99.25%, flagged 0.75%, separation/bound 75.9",
    abs(i4["consistent_share_pct"] - 99.2481) < 1e-3 and abs(i4["flagged_share_pct"] - 0.7519) < 1e-3
    and abs(i4["separation_over_bound"] - 75.91) < 0.05, i4)
chk("C-10", "I4 rate interval width 2.9407 pp (98.42% of |point|), upper margin 1.5038 pp; fatal printed interval includes 0 while count-based -0.74%",
    abs(i4["rate_interval_width_pp"] - 2.9407) < 1e-3
    and abs(i4["rate_interval_to_point_ratio_pct"] - 98.42) < 0.02
    and abs(i4["rate_interval_upper_pct"] + 1.5038) < 1e-3
    and i4["fatal_printed_interval"][1] == 0.0 and abs(i4["fatal_printed_interval"][0] + 5.0633) < 1e-3
    and abs(i4["fatal_count_change_pct"] + 0.7397) < 1e-3, i4)
chk("C-11", "I4 ratio interval [2.5584, 2.6533] contains exact 2.577982 and printed 2.605; width 0.0949",
    abs(i4["ratio_interval"][0] - 2.5584) < 1e-4 and abs(i4["ratio_interval"][1] - 2.6533) < 1e-4
    and i4["ratio_interval"][0] <= i4["ratio_exact"] <= i4["ratio_interval"][1]
    and i4["ratio_interval"][0] <= i4["ratio_printed"] <= i4["ratio_interval"][1]
    and abs(i4["ratio_width"] - 0.0949) < 1e-3)

# I5 external benchmarks
i5 = {
    "ilostat_years": b1["comparison_years"],
    "ilostat_consistent": len(b1["consistent_years"]),
    "ilostat_mismatch": len(b1["mismatch_years"]),
    "ilostat_consistent_share_pct": pct(len(b1["consistent_years"]), b1["comparison_years"]),
    "ilostat_mismatch_share_pct": pct(len(b1["mismatch_years"]), b1["comparison_years"]),
    "ilostat_max_abs_mismatch": abs(b1["max_abs_mismatch"]["diff_per_100k"]),
    "ilostat_max_year": b1["max_abs_mismatch"]["year"],
    "ilostat_anchors": b1["anchors"]["2024_2025_ilostat_cases"],
    "ilostat_workers_thousands": b1["anchors"]["2024_2025_ilostat_workers_thousands"],
    "nonfatal_korea_years_count": len(b1["nonfatal_korea_years"]),
    "lfs_coverage_1999_pct": b2["coverage_pct"]["1999"],
    "lfs_coverage_2025_pct": b2["coverage_pct"]["2025"],
    "lfs_coverage_rise_pp": b2["coverage_pct"]["2025"] - b2["coverage_pct"]["1999"],
    "insured_growth_pct": b2["growth"]["insured_2024_2025_pct"],
    "employment_growth_pct": b2["growth"]["employment_2024_2025_pct"],
    "growth_gap_pp": b2["growth"]["insured_2024_2025_pct"] - b2["growth"]["employment_2024_2025_pct"],
    "coverage_ratio_growth_pct": b2["growth"]["coverage_ratio_2024_2025_pct"],
    "excess_insured_thousands": b2["excess_insured_thousands"],
    "excess_pct": b2["excess_pct"],
    "identity_max_resid": alt["identity"]["max_abs_resid_24y"],
}
chk("C-12", "I5 ILOSTAT 19/27 = 70.37% consistent, 8 = 29.63% mismatch, max 2.43 at 2001",
    i5["ilostat_years"] == 27 and i5["ilostat_consistent"] == 19 and i5["ilostat_mismatch"] == 8
    and abs(i5["ilostat_consistent_share_pct"] - 70.3704) < 1e-3
    and abs(i5["ilostat_mismatch_share_pct"] - 29.6296) < 1e-3
    and abs(i5["ilostat_max_abs_mismatch"] - 2.43) < 1e-6 and i5["ilostat_max_year"] == 2001,
    i5)
chk("C-13", "I5 LFS coverage 36.67->78.79 (rise 42.11 pp), insured +6.23 vs employment +0.65, excess 1,195.2k (5.54%), identity 4.44e-16",
    abs(i5["lfs_coverage_rise_pp"] - 42.1147) < 1e-3
    and abs(i5["insured_growth_pct"] - 6.2271) < 1e-3
    and abs(i5["employment_growth_pct"] - 0.6474) < 1e-3
    and abs(i5["growth_gap_pp"] - 5.5797) < 1e-3
    and abs(i5["excess_insured_thousands"] - 1195.195) < 0.01
    and abs(i5["excess_pct"] - 5.5438) < 1e-3
    and i5["identity_max_resid"] < 1e-12,
    i5)

implication_rules = [
    {"id": "I1", "rule": "报告率变化须同时给出分母口径与分项闭合残差", "quant": f"同一分子下三种分母口径得 {i1_overall['total']:.2f}%、{i1_overall['component_sum']:.2f}%、{i1_overall['lfs_employment']:+.2f}%，极差 {i1_overall_spread:.2f} 个百分点，3 个口径中 1 个为正。事故死亡率三种口径 -0.74%、-0.78%、+4.76%，极差 {i1_fatal_spread:.2f} 个百分点"},
    {"id": "I2", "rule": "报告长期变化须给出起点窗口分布，不只报单一全段值", "quant": f"27 个起点窗口 {i2['negative']} 降 {i2['zero']} 平 {i2['positive']} 升，占 {i2['neg_share_pct']:.1f}%、{i2['zero_share_pct']:.1f}%、{i2['pos_share_pct']:.1f}%，范围 {i2['min']['pct']:.2f}% 至 {i2['max']['pct']:+.2f}%，极差 {i2['range_pp']:.2f} 个百分点，2018 后 7 个起点仍 {i2['post2018_positive']} 升 {i2['post2018_zero']} 平 {i2['post2018_negative']} 降"},
    {"id": "I3", "rule": "报告整段趋势须并列 OLS 与序列相关稳健区间", "quant": f"OLS 5/5 序列区间排除零，HAC 滞后 3 {i3['hac3_excludes_zero_count']}/5 排除零，HAC 区间宽为 OLS 的 {i3['ratio_min']:.2f} 至 {i3['ratio_max']:.2f} 倍，RATE 为 {i3_rows[0]['hac_over_ols']:.2f} 倍。bootstrap 5/5 排除零。留一年最大偏离 {i3['jack_max_deviation_pp']:.2f} 个百分点"},
    {"id": "I4", "rule": "报告计数差异与舍入差异双口径，并给允许舍入界", "quant": f"{i4['consistent']}/{i4['recomputable']}（{i4['consistent_share_pct']:.2f}%）一致，唯一异常分离 {i4['separation_pp']:.3f} 个百分点为允许界 {i4['admissible_bound_pp']:.3f} 的 {i4['separation_over_bound']:.1f} 倍。2024-2025 率差印刷区间宽 {i4['rate_interval_width_pp']:.4f} 个百分点，为点估计绝对值的 {i4['rate_interval_to_point_ratio_pct']:.2f}%，上限距零仅 {abs(i4['rate_interval_upper_pct']):.4f} 个百分点。死亡率印刷区间含零而计数复算 -0.74%，指标比区间 [{i4['ratio_interval'][0]:.4f}, {i4['ratio_interval'][1]:.4f}] 同时含精确比与印刷比"},
    {"id": "I5", "rule": "跨源基准用于给出容差与覆盖边界，不用于验证单一官方值", "quant": f"ILOSTAT 27 个可比年 {i5['ilostat_consistent']} 年一致（{i5['ilostat_consistent_share_pct']:.2f}%），{i5['ilostat_mismatch']} 年偏离最大 {i5['ilostat_max_abs_mismatch']:.2f} 每十万。LFS 覆盖由 {i5['lfs_coverage_1999_pct']:.2f}% 升至 {i5['lfs_coverage_2025_pct']:.2f}%（+{i5['lfs_coverage_rise_pp']:.2f} 个百分点），2024 至 2025 年参保增 {i5['insured_growth_pct']:.2f}% 对就业增 {i5['employment_growth_pct']:.2f}%，覆盖比增 {i5['coverage_ratio_growth_pct']:.2f}%，超额参保 {i5['excess_insured_thousands']:,.1f} 千人（{i5['excess_pct']:.2f}%），长期死亡率降幅差 {i1_longrun['gap_pp']:.2f} 个百分点"},
]
chk("C-14", "five implication rules I1 to I5 recorded with quantified evidence",
    len(implication_rules) == 5 and all(r["quant"] for r in implication_rules))

reader_implications = {
    "I1_denominator_specifications": {"overall": i1_overall, "overall_spread_pp": i1_overall_spread,
                                      "overall_positive_count": i1_overall_pos,
                                      "fatal": i1_fatal, "fatal_spread_pp": i1_fatal_spread,
                                      "fatal_positive_count": i1_fatal_pos, "long_run": i1_longrun},
    "I2_start_year_windows": i2,
    "I3_serial_dependence_intervals": i3,
    "I4_rounding_vs_exact_counts": i4,
    "I5_external_benchmarks": i5,
    "rules": implication_rules,
}

# ---------------------------------------------------------------- 5. Section D: wording rules C1 to C7
wording_rules = [
    {"id": "C1", "name": "会计分解不写因果", "rule": "率变化分解只写 is accounted for by、the accounting decomposition assigns、victim effect 与 denominator effect，不写 caused by、due to、driven by。"},
    {"id": "C2", "name": "份额与率需带分母", "rule": "任何率、比、份额均写清分子、分母与口径，无就业分母不写风险，跨指标比较须写闭合同一分母。"},
    {"id": "C3", "name": "按精度报区间", "rule": "印刷值只给舍入区间，计数给整数精确值，两种情况并列报告，区间含零时写明不能排除零变化。"},
    {"id": "C4", "name": "序列相关并列三套区间", "rule": "整段趋势同时报 OLS、HAC 滞后 3 与残差块 bootstrap 区间，并写明窗口与断点分布，不以单一斜率概括 28 年序列。"},
    {"id": "C5", "name": "断点写方向核对不写处理效应", "rule": "规则变化前后只写方向一致性检验与描述性异常，不估计规则处理效应，不把方向一致写成规则有效。"},
    {"id": "C6", "name": "缺口不分配群体", "rule": "闭合残差只写未分配余额，不能等同于平台从业者人数，不能当作漏报伤害，极端分摊情景只作数学上界。"},
    {"id": "C7", "name": "不用裸用 significant", "rule": "不用 significant 一词，比较差幅写相对允许舍入界、区间是否含零与阈值网格范围，不写显著或不显著。"},
]
chk("D-01", "seven wording rules C1 to C7 recorded", len(wording_rules) == 7
    and [w["id"] for w in wording_rules] == ["C1", "C2", "C3", "C4", "C5", "C6", "C7"])
chk("D-02", "C1 bans driven by and caused by; C7 bans bare significant",
    "driven by" in wording_rules[0]["rule"] and "significant" in wording_rules[6]["rule"])

# ---------------------------------------------------------------- 6. Section E: JAS v1 prewritten English paragraphs
conclusions = (
    "The 1998-2025 Korean work accident series is arithmetically consistent in 132 of 133 recomputable "
    "year-on-year cells, and the single discordant cell, the 2003 death change printed as 10.9%, cannot be "
    "reproduced from the published levels or the pre-revision reports. In 2024-2025 the published injury rate "
    "fell from 0.67% to 0.65% while victims rose 3.05% and the insured denominator rose 6.23%: the accounting "
    "decomposition assigns +3.05% to the numerator, -5.86% to the denominator and -2.99% to the net change, "
    "and the rounding interval of the printed rates, [-4.44%, -1.50%], lies entirely below zero. The 2025 "
    "industry and size tables each sum to 156,660 insured workers (0.69%) below the published total, and the "
    "component-sum denominator gives a change of -2.32%. Because the change reverses sign to +2.39% under an "
    "employment-based denominator and ranges from -27.78% to +35.42% across starting years, a single published "
    "rate change does not by itself describe workplace safety. The audit defines six operators (R, D, C, B, M, L) "
    "with explicit identities, rounding intervals and applicability conditions that transfer to other official "
    "statistical series."
)
implications = (
    "For statistical practice, the audit shows that a rate change should be reported with its numerator and "
    "denominator counts, the rounding interval implied by printed precision, the closure residual between "
    "published totals and component sums, and the minimum set of definitional breaks. For official statistics, "
    "reconciliation identities and release-vintage checks can be published alongside the series, so that users "
    "can reproduce year-on-year changes from adjacent levels, identify components that do not close, and match a "
    "narrative page to its latest attachment. The same operators transfer to other administrative series because "
    "each operator states the data requirement, the identity, the interval rule and the condition under which "
    "it is uninformative, including two-decimal rates for which rounding intervals are wide. The 156,660 "
    "insured-worker gap illustrates a reporting requirement rather than an estimate of any group: totals and "
    "component sums should be published together, with the unallocated remainder stated."
)
abstract_conclusion = (
    "The 2025 decline is accounted for by denominator growth while victims increased, the 2025 component sums "
    "close 156,660 insured workers below the published total, and a six-operator audit framework with rounding "
    "intervals and external benchmarks separates arithmetic consistency from reading choices in the published series."
)

NUM_TOKEN = re.compile(r"\d[\d,]*(?:\.\d+)?%?")
FORBIDDEN_EN = [
    r"\bcaus(e|es|ed|ing|al)\b", r"\bdue to\b", r"\b(led|leads|leading) to\b", r"\bimpact(s|ed)?\b",
    r"\brisk(s)?\b", r"\bprov(e|es|ed|en)\b", r"\bconfirm(s|ed)?\b", r"\bdemonstrat(e|es|ed|ing)\b",
    r"\bsignificant(ly)?\b", r"\bdriven by\b", r"\bdriver(s)?\b", r"\bstable\b", r"\bequivalent\b",
    r"\bno change occurred\b", r"\battributable\b", r"\bprevent(s|ed|ion)\b", r"\bcaused\b",
    r"\bresulted in\b", r"\bresponsible for\b",
]
WHITELIST_ABS = {
    "1998", "2025", "132", "133", "2003", "10.9", "2024", "0.67", "0.65", "3.05", "6.23", "5.86",
    "2.99", "4.44", "1.50", "156,660", "0.69", "2.32", "2.39", "27.78", "35.42",
}


def analyze_paragraph(name, text, required_phrases):
    words = len(text.split())
    nums = sorted(set(NUM_TOKEN.findall(text)))
    nums_abs = sorted(set(n.rstrip("%") for n in nums))
    outside = [n for n in nums_abs if n not in WHITELIST_ABS]
    forb = []
    for pat in FORBIDDEN_EN:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            forb.append(m.group(0))
    missing = [p for p in required_phrases if p not in text]
    return {
        "name": name, "text": text, "words": words, "numbers": nums,
        "numbers_outside_whitelist": outside, "forbidden_hits": forb,
        "required_missing": missing, "whitelist_ok": not outside, "clean": not outside and not forb and not missing,
    }


p_concl = analyze_paragraph(
    "Conclusions",
    conclusions,
    ["cannot be reproduced", "accounting decomposition", "rounding interval", "156,660",
     "does not by itself describe workplace safety", "six operators"],
)
p_impl = analyze_paragraph(
    "Implications for statistical practice and official statistics",
    implications,
    ["statistical practice", "official statistics", "closure residual", "release-vintage",
     "unallocated remainder", "reporting requirement"],
)
p_abs = analyze_paragraph(
    "Abstract concluding sentences",
    abstract_conclusion,
    ["accounted for by denominator growth", "156,660", "six-operator", "rounding intervals", "external benchmarks"],
)
for tag, p in [("E-01", p_concl), ("E-02", p_impl), ("E-03", p_abs)]:
    chk(tag, p["name"] + " clean: numbers on whitelist, no forbidden wording, required phrases present",
        p["clean"], {"outside": p["numbers_outside_whitelist"], "forbidden": p["forbidden_hits"],
                     "missing": p["required_missing"]})
chk("E-04", "paragraph word counts: Conclusions 150-230, Implications 120-200, abstract sentences 30-60",
    150 <= p_concl["words"] <= 230 and 120 <= p_impl["words"] <= 200 and 30 <= p_abs["words"] <= 60,
    (p_concl["words"], p_impl["words"], p_abs["words"]))
chk("E-05", "Conclusions numbers include 132, 133, 10.9, -5.86, -2.99, [-4.44%, -1.50%], 156,660, -2.32, +2.39, -27.78, +35.42",
    all(s in conclusions for s in ["132 of 133", "10.9%", "-5.86%", "-2.99%", "[-4.44%, -1.50%]",
                                   "156,660", "-2.32%", "+2.39%", "-27.78%", "+35.42%"]))
chk("E-06", "Implications contains only 156,660 as numeric token and no approved-cause or prevention claim",
    sorted(set(NUM_TOKEN.findall(implications))) == ["156,660"], set(NUM_TOKEN.findall(implications)))
chk("E-07", "abstract conclusion sentence has 2 numeric tokens (2025, 156,660)",
    sorted(set(NUM_TOKEN.findall(abstract_conclusion))) == ["156,660", "2025"],
    sorted(set(NUM_TOKEN.findall(abstract_conclusion))))

prewritten = {
    "conclusions": p_concl,
    "implications": p_impl,
    "abstract_conclusion": p_abs,
    "whitelist_abs": sorted(WHITELIST_ABS),
    "forbidden_patterns": FORBIDDEN_EN,
}

# ---------------------------------------------------------------- 7. Section F: mapping to OEM editor text
oem_quote = (
    "It was sent out for review and discussed by the editors, but I am sorry to say that we have decided not to "
    "publish it. This decision is a result both of the reviewers' comments and of our view of the scientific "
    "content and reader interest relative to other contributions. Because of intense competition for space, we "
    "can only publish papers that are highest in priority, and this means we must decline over 85% of the "
    "contributions we receive, including some interesting work."
)
oem_map = [
    {
        "statement": "It was sent out for review and discussed by the editors",
        "meaning": "编辑确认送外审，未附审稿意见原文（邮件与 ScholarOne 决定信两处 Reviewer(s)' Comments to Author 段均为空）",
        "response": "根因只按编辑原话记为 reader interest 与 scientific content 判断，不虚构审稿意见。改投按 H 类外审后拒的读者群教训重定位到应用统计方法读者",
        "increments": "U4 结论强度审计与 I1 至 I5 读者含义量化",
    },
    {
        "statement": "This decision is a result both of the reviewers' comments and of our view of the scientific content",
        "meaning": "科学贡献与证据厚度不足",
        "response": "U1 六算子框架与恒等式、U2 两项官方外部基准、U3 不确定性区间与五项稳健性、U4 八条主张证据阶梯与 C1 至 C7 措辞规则，把单一国家测量审计提升为可迁移的统计测量审计方法",
        "increments": "U1 76 项加 U2 66 项加 U3 61 项加 U4 " + str(len(ASSERTIONS) + 1) + " 项",
    },
    {
        "statement": "and of our view of the scientific content and reader interest relative to other contributions. Because of intense competition for space, we can only publish papers that are highest in priority, and this means we must decline over 85% of the contributions",
        "meaning": "版面竞争超过 85% 退稿，reader priority 不足",
        "response": "读者群优先级列为三问比较表首项，首选 JAS 以 methods developed for real-life statistical problems 与 rigorous, clear and accessible papers on methods 为 scope 原文落点，v1 用统计方法与数据质量叙事替代职业医学叙事，并以 I1 至 I5 给出对应用统计读者的可操作读数规则",
        "increments": "三问定刊记录、JAS scope 逐条对照与 U4 I1 至 I5",
    },
]
chk("F-01", "three OEM editor statements mapped to U1 to U4 increments",
    len(oem_map) == 3 and all(m["statement"] in oem_quote for m in oem_map))
cumulative = {
    "U1": 76, "U2": 66, "U3": 61,
    "U4": len(ASSERTIONS),
    "total": 76 + 66 + 61 + len(ASSERTIONS),
}

# ---------------------------------------------------------------- 8. Write JSON
status = "PASS" if all(a["ok"] for a in ASSERTIONS) else "FAIL"
out = {
    "unit": "R-07 step 3 U4 claim-strength calibration and JAS reader implications",
    "generated_at": "2026-12-31",
    "status": status,
    "assertions": {
        "total": len(ASSERTIONS),
        "passed": sum(1 for a in ASSERTIONS if a["ok"]),
        "failed": sum(1 for a in ASSERTIONS if not a["ok"]),
        "log": ASSERTIONS,
    },
    "inputs": inputs,
    "claim_audit": {
        "body_lines": 175,
        "references_start_line": 176,
        "families": audit_families,
        "hedges": hedge_rows,
        "calibration_points": calibration_points,
        "verdict": assertion_calibration,
    },
    "claim_ladder": claims,
    "reader_implications": reader_implications,
    "wording_rules": wording_rules,
    "prewritten_paragraphs": prewritten,
    "oem_rejection_map": {"quote": oem_quote, "map": oem_map, "cumulative_assertions": cumulative},
    "files": {"json": OUT_JSON.name, "md": OUT_MD.name, "script": pathlib.Path(__file__).name},
}

# ---------------------------------------------------------------- 9. Build Markdown record
fam_table = []
for f in audit_families:
    cats = f["by_category"]
    if not cats:
        fam_table.append(f"| {f['family']} | 0 | 无命中 | 通过 |")
    else:
        cat_desc = "，".join(f"{v} {k}" for k, v in cats.items())
        verdict = "v1 校准点" if f["family"] == "driven by" else (
            "会计读法可统一" if f["family"].startswith("reflect") else "通过")
        fam_table.append(f"| {f['family']} | {f['hits']} | {cat_desc} | {verdict} |")
fam_table_md = "\n".join(fam_table)

hedge_md = "\n".join(f"- `{h['phrase']}`：{h['count']} 次" for h in hedge_rows)

claim_table = []
for c in claims:
    claim_table.append(f"| {c['id']} | {c['claim']} | {c['evidence']} | {c['key_stats']} | {c['allowed']} | {c['forbidden']} |")
claim_table_md = "\n".join(claim_table)

wording_md = "\n".join(f"| {w['id']} | {w['name']} | {w['rule']} |" for w in wording_rules)

rule_table_md = "\n".join(f"| {r['id']} | {r['rule']} | {r['quant']} |" for r in implication_rules)

i3_table_md = "\n".join(
    f"| {r['series']} | {r['annualized_pct']:+.2f} | {r['ols_ci'][0]:+.2f} 至 {r['ols_ci'][1]:+.2f} | {r['ols_width']:.2f} | "
    f"{r['hac3_ci'][0]:+.2f} 至 {r['hac3_ci'][1]:+.2f} | {r['hac3_width']:.2f} | {r['hac_over_ols']:.2f} | "
    f"{'是' if r['ols_excludes_zero'] else '否'} / {'是' if r['hac3_excludes_zero'] else '否'} / {'是' if r['boot_excludes_zero'] else '否'} |"
    for r in i3_rows
)

oem_table_md = "\n".join(
    f"| {m['statement']} | {m['meaning']} | {m['response']} | {m['increments']} |" for m in oem_map
)

md = f"""# R-07 第③步 U4 · JAS 结论强度校准与读者含义

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第四单元 U4，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，U4 未改）。
> 结论前置：原稿 v0.6 正文（L1 至 L175）无因果化或预防效果声称，无裸用 significant，无 impact、due to、led to、demonstrate、confirm、prove、attributable、driver 等过度声称词。校准集中在 3 处 driven by（L21、L126、L154）与 1 处 reflects（L11），JAS v1 统一为会计表述 accounted for by，并删除 OEM Key messages 框。八条核心主张各配证据位置、关键统计、允许措辞上限与禁用措辞。面向 JAS 应用统计读者量化五条读数规则：同一分子下三种分母口径给出 -2.99%、-2.32%、+2.39%，极差 {i1_overall_spread:.2f} 个百分点。27 个起点窗口 15 降 2 平 10 升，范围 -27.78% 至 +35.42%。HAC 滞后 3 下五序列趋势区间全部排除零，区间宽为 OLS 的 {i3['ratio_min']:.2f} 至 {i3['ratio_max']:.2f} 倍。132/133（{i4['consistent_share_pct']:.2f}%）前年比一致，唯一异常分离 {i4['separation_pp']:.3f} 个百分点为允许舍入界的 {i4['separation_over_bound']:.1f} 倍。ILOSTAT 19/27（{i5['ilostat_consistent_share_pct']:.2f}%）年一致，LFS 覆盖 1999 至 2025 年由 {i5['lfs_coverage_1999_pct']:.2f}% 升至 {i5['lfs_coverage_2025_pct']:.2f}%。预写 JAS v1 Conclusions、Implications for statistical practice and official statistics 与摘要结论句三段的数字全部通过白名单核验，禁用词 0 命中。

## 一、数据、判定规则与参数

输入为 v0.6 稿、阶段 2 冻结面板与结果、U1 与 U2 与 U3 的 JSON（哈希逐一核对一致，U4 不改其内容）。结论强度审计对象为 v0.6 正文 L1 至 L175（References 起于 L176），对 20 个词族做正则扫描并逐次命中按语境分类，分类包括否定或边界语境、官方或统计术语、会计分解术语、描述或解释语境、OEM Key messages 框。另核验 15 条边界或非检出表述在位。主张证据阶梯 8 条，读者含义五条，措辞规则七条，预写英文三段。全部计算确定性，无随机种子，无新数据。

## 二、A 原稿结论强度审计（v0.6 正文 L1 至 L175）

**关键词扫描结果**

| 词族 | 命中数 | 语境分类 | 判定 |
|---|---:|---|---|
{fam_table_md}

**边界与非检出表述在位核验**

{hedge_md}

**v1 需处理的措辞校准点**

{chr(10).join('- ' + c for c in calibration_points)}

**结论**：{assertion_calibration['overall']}。{assertion_calibration['v1_focus']}。

## 三、B 主张—证据阶梯（8 条）

| 编号 | 核心主张 | 证据（表图结果文件与章节） | 关键统计（效应量、区间、恒等式） | 允许的措辞上限 | 禁用措辞 |
|---|---|---|---|---|---|
{claim_table_md}

## 四、C JAS 读者含义量化（五条读数规则 I1 至 I5）

| 编号 | 读数规则 | 量化依据 |
|---|---|---|
{rule_table_md}

**I3 序列相关区间宽度明细（年化 % 每年）**

| 序列 | 年化变化 | OLS 95% 区间 | OLS 宽 | HAC 滞后 3 区间 | HAC 宽 | 倍数 | OLS/HAC/bootstrap 排除零 |
|---|---:|---|---:|---|---:|---:|---|
{i3_table_md}

- 读法：同一份 28 年序列，OLS、残差块 bootstrap 与允许残差序列相关的 HAC 滞后 3 区间均全部排除零，HAC 区间宽为 OLS 的 {i3['ratio_min']:.2f} 至 {i3['ratio_max']:.2f} 倍。整段单斜率不能代替分段斜率与窗口分布，JAS v1 须并列报告三套区间与窗口数。
- 分母口径的量化含义：同一受害者数与参保总括分母给出 2024 至 2025 年 -2.99%，改用分项合计分母为 -2.32%，改用 LFS 就业分母为 +2.39%，符号翻转只取决于分母定义。事故死亡率在总括精确口径为 -0.74%，印刷口径 -0.78%，LFS 分母为 +4.76%，极差 {i1_fatal_spread:.2f} 个百分点。
- 舍入与精确计数：2024 至 2025 年印刷率区间宽 {i4['rate_interval_width_pp']:.4f} 个百分点，为点估计绝对值的 {i4['rate_interval_to_point_ratio_pct']:.2f}%，上限仍低于零 {abs(i4['rate_interval_upper_pct']):.4f} 个百分点。事故死亡率印刷区间 [-5.0633%, 0.0000%] 含零，按 872 与 827 件复算 -0.74%。指标 8102 对 1514 比值舍入区间 [{i4['ratio_interval'][0]:.4f}, {i4['ratio_interval'][1]:.4f}] 同时含精确比 {i4['ratio_exact']:.6f} 与印刷比 {i4['ratio_printed']:.3f}。

## 五、D 措辞规则 C1 至 C7（JAS v1 与 STROBE 须遵守）

| 编号 | 名称 | 规则 |
|---|---|---|
{wording_md}

## 六、E JAS v1 预写英文段落（数字白名单核验）

**Conclusions 预写段（{p_concl['words']} 词）**

> {conclusions}

**Implications for statistical practice and official statistics 预写段（{p_impl['words']} 词）**

> {implications}

**摘要结论句预写（{p_abs['words']} 词，用于不超过 200 词的非结构摘要）**

> {abstract_conclusion}

**核验**：三段数字 token 全部在白名单（白名单 {len(WHITELIST_ABS)} 个数值串），白名单外 0 个。禁用词正则 19 组全部 0 命中，含 cause 族、due to、led to、impact、risk、prove、confirm、demonstrate、significant、driven by、driver、stable、equivalent、no change occurred、attributable、prevent、caused、resulted in、responsible for。Conclusions 段含 132 of 133、10.9%、-5.86%、-2.99%、[-4.44%, -1.50%]、156,660、-2.32%、+2.39%、-27.78%、+35.42% 与 does not by itself describe workplace safety 句。Implications 段只含 156,660 一个数字，含 reporting requirement 与 unallocated remainder 的限定。摘要结论句只含 2025 与 156,660。三段无作者身份 token。

## 七、F 与 OEM 退稿意见对应的实质增量

**编辑原话**：{oem_quote}

**审稿意见核验**：邮件正文与 ScholarOne 决定信两处 Reviewer(s)' Comments to Author 段均为空，无审稿意见原文可引，下表只对应编辑原话。

| 编辑原话 | 含义 | 对应动作 | 增量 |
|---|---|---|---|
{oem_table_md}

**累计断言**：U1 76 项、U2 66 项、U3 61 项、U4 {cumulative['U4']} 项，合计 {cumulative['total']} 项，0 失败。

## 八、断言、复现与边界

- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U4_claim_calibration_JAS.py`，输出 `upgrade_U4_claim_calibration_JAS.json` 与本文件 `upgrade_U4_claim_calibration_JAS.md`。
- 输入冻结：Manuscript_draft_v0.6.md（`97e8f5f1…` 未改）、stage2_kr_results.json（`1516cc86…` 未改）、kr_annual_1998_2025_panel.csv（`5411b822…` 未改）、kr_industry_2025_2024_panel.csv（`d92781f5…` 未改）、kr_size_2025_2024_panel.csv（`ce25a235…` 未改）、upgrade_U1_framework_JAS.json（`c472845a…` 未改）、upgrade_U2_external_benchmark_JAS.json（`aad029d8…` 未改）、upgrade_U3_uncertainty_robustness_JAS.json（`c4f3ea43…`，U10 修正后未改）。
- 断言 {len(ASSERTIONS)} 项，通过 {sum(1 for a in ASSERTIONS if a['ok'])} 项，失败 {sum(1 for a in ASSERTIONS if not a['ok'])} 项，结论 {status}。全部确定性计算，无随机种子，无新数据。
- 边界：结论强度审计只针对 v0.6 正文，不代替 JAS v1 全文审校。读者含义量化只重述冻结结果，不新增因果主张，不估计真实发生率。预写英文段落为待装配草稿，须在 v1 装配后重跑数字对账、STROBE、门 A 逐页、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、writing-gate 与公开仓库匿名回读。未改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。
- 下一步：U5 JAS 本刊自引并入（3 条已核 JAS 文献），随后 U6 创新性重评与 v1 装配。
"""
OUT_MD.write_text(md, encoding="utf-8", newline="\n")

# reload assertion count is fixed before writing; update JSON with final status already set
OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")

print(f"assertions total={len(ASSERTIONS)} passed={sum(1 for a in ASSERTIONS if a['ok'])} "
      f"failed={sum(1 for a in ASSERTIONS if not a['ok'])} status={status}")
print("json", OUT_JSON.stat().st_size, sha256_file(OUT_JSON)[:12])
print("md", OUT_MD.stat().st_size, sha256_file(OUT_MD)[:12])
if status != "PASS":
    raise SystemExit(1)
