# -*- coding: utf-8 -*-
"""Independent verification for R-07 step 3 U4 (claim calibration and reader implications) deliverables and progress notes."""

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

import hashlib
import json
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
STAGE3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
STAGE2 = PIPE / "阶段2-B-韩国工作事故统计测量审计"
SRC = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = SRC / "logs"
RESULT = SRC / "verify_r07_step3_u4_20261231_result.json"

CHECKS = []


def chk(cid, desc, cond, detail=""):
    CHECKS.append({"id": cid, "desc": desc, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def text(p):
    return pathlib.Path(p).read_text(encoding="utf-8")


# frozen inputs
v06 = STAGE3 / "Manuscript_draft_v0.6.md"
chk("V-01", "v0.6 unchanged 97e8f5f1...", sha(v06).startswith("97e8f5f1187ae7c5") and v06.stat().st_size == 36528)
s2 = STAGE2 / "stage2_kr_results.json"
chk("V-02", "stage2 results unchanged 1516cc86...", sha(s2).startswith("1516cc86d57a6868") and s2.stat().st_size == 14426)
for n, exp in {
    "kr_annual_1998_2025_panel.csv": "5411b82266dba353",
    "kr_industry_2025_2024_panel.csv": "d92781f5862475e1",
    "kr_size_2025_2024_panel.csv": "ce25a2354bf2a8fd",
}.items():
    chk("V-P-" + n[:6], n + " hash unchanged", sha(STAGE2 / n).startswith(exp))
u1 = STAGE3 / "upgrade_U1_framework_JAS.json"
u2 = STAGE3 / "upgrade_U2_external_benchmark_JAS.json"
u3 = STAGE3 / "upgrade_U3_uncertainty_robustness_JAS.json"
chk("V-U1", "U1 json unchanged c472845a 10811", sha(u1).startswith("c472845a4ea954ac") and u1.stat().st_size == 10811)
chk("V-U2", "U2 json unchanged aad029d8 27000", sha(u2).startswith("aad029d8967320bd") and u2.stat().st_size == 27000)
chk("V-U3", "U3 json unchanged f474dd92 24421", sha(u3).startswith("f474dd922840") and u3.stat().st_size == 24421)

# U4 deliverables
u4_json = STAGE3 / "upgrade_U4_claim_calibration_JAS.json"
u4_md = STAGE3 / "upgrade_U4_claim_calibration_JAS.md"
u4_py = STAGE3 / "upgrade_U4_claim_calibration_JAS.py"
j = json.loads(u4_json.read_text(encoding="utf-8"))
chk("V-10", "U4 JSON PASS with 55 assertions 0 failed",
    j["status"] == "PASS" and j["assertions"]["total"] == 55 and j["assertions"]["failed"] == 0, j["assertions"])
ca = j["claim_audit"]
fam = {f["family"]: f for f in ca["families"]}
chk("V-11", "claim audit 20 families; driven by 3 at L21/L126/L154; cause 7; effect 10; 11 families zero",
    len(ca["families"]) == 20
    and fam["driven by"]["hits"] == 3
    and [h["line"] for h in fam["driven by"]["items"]] == [21, 126, 154]
    and fam["cause 族（all-cause 与 causal）"]["hits"] == 7
    and fam["effect 族"]["hits"] == 10
    and fam["impact 族"]["hits"] == 0 and fam["due to"]["hits"] == 0
    and fam["significant 族"]["hits"] == 0 and fam["driver 族"]["hits"] == 0,
    {k: v["hits"] for k, v in fam.items()})
chk("V-12", "15 boundary phrases in place; cannot be reproduced 2",
    len(ca["hedges"]) == 15
    and all(h["count"] == h["expected"] for h in ca["hedges"])
    and [h for h in ca["hedges"] if h["phrase"] == "cannot be reproduced"][0]["count"] == 2)
chk("V-13", "8 claims, 5 implication rules I1 to I5, 7 wording rules C1 to C7",
    len(j["claim_ladder"]) == 8
    and [r["id"] for r in j["reader_implications"]["rules"]] == ["I1", "I2", "I3", "I4", "I5"]
    and [w["id"] for w in j["wording_rules"]] == ["C1", "C2", "C3", "C4", "C5", "C6", "C7"])
ri = j["reader_implications"]
i1 = ri["I1_denominator_specifications"]
chk("V-14", "I1 overall -2.99/-2.32/+2.39 spread 5.38; fatal -0.74/-0.78/+4.76 spread 5.54",
    abs(i1["overall"]["total"] + 2.9879) < 1e-3 and abs(i1["overall"]["component_sum"] + 2.3153) < 1e-3
    and abs(i1["overall"]["lfs_employment"] - 2.3902) < 1e-3 and abs(i1["overall_spread_pp"] - 5.3781) < 1e-3
    and abs(i1["fatal"]["official_count_total"] + 0.7397) < 1e-3
    and abs(i1["fatal"]["ilostat_printed"] + 0.7772) < 1e-3
    and abs(i1["fatal"]["lfs_employment"] - 4.7631) < 1e-3 and abs(i1["fatal_spread_pp"] - 5.5403) < 1e-3,
    (i1["overall"], i1["fatal"]))
i2 = ri["I2_start_year_windows"]
chk("V-15", "I2 27 windows 15/2/10, range 63.20, post-2018 4/1/2",
    i2["n_windows"] == 27 and (i2["negative"], i2["zero"], i2["positive"]) == (15, 2, 10)
    and abs(i2["range_pp"] - 63.20) < 1e-6
    and (i2["post2018_positive"], i2["post2018_zero"], i2["post2018_negative"]) == (4, 1, 2), i2)
i3 = ri["I3_serial_dependence_intervals"]
chk("V-16", "I3 OLS 5/5, HAC3 1/5, bootstrap 5/5; HAC/OLS width 11.26 to 12.94; jackknife 0.65",
    i3["ols_excludes_zero_count"] == 5 and i3["hac3_excludes_zero_count"] == 1
    and i3["boot_excludes_zero_count"] == 5
    and abs(i3["ratio_min"] - 11.26) < 0.02 and abs(i3["ratio_max"] - 12.94) < 0.02
    and abs(i3["jack_max_deviation_pp"] - 0.65) < 0.005,
    (i3["ratio_min"], i3["ratio_max"], i3["jack_max_deviation_pp"]))
i4 = ri["I4_rounding_vs_exact_counts"]
chk("V-17", "I4 132/133=99.25%, separation 7.126 vs bound 0.094 (75.9x), rate interval width 2.9407 pp, fatal printed includes 0",
    abs(i4["consistent_share_pct"] - 99.2481) < 1e-3
    and abs(i4["separation_pp"] - 7.1257) < 1e-3 and abs(i4["admissible_bound_pp"] - 0.0939) < 1e-3
    and abs(i4["separation_over_bound"] - 75.91) < 0.05
    and abs(i4["rate_interval_width_pp"] - 2.9407) < 1e-3
    and i4["fatal_printed_interval"][1] == 0.0
    and abs(i4["fatal_count_change_pct"] + 0.7397) < 1e-3,
    i4)
i5 = ri["I5_external_benchmarks"]
chk("V-18", "I5 ILOSTAT 19/27=70.37%, max 2.43; LFS coverage 36.67->78.79 (+42.11 pp); growth gap 5.58 pp; excess 1195.2k",
    i5["ilostat_consistent"] == 19 and i5["ilostat_mismatch"] == 8
    and abs(i5["ilostat_consistent_share_pct"] - 70.3704) < 1e-3
    and abs(i5["ilostat_max_abs_mismatch"] - 2.43) < 1e-6
    and abs(i5["lfs_coverage_rise_pp"] - 42.1147) < 1e-3
    and abs(i5["growth_gap_pp"] - 5.5797) < 1e-3
    and abs(i5["excess_insured_thousands"] - 1195.195) < 0.01, i5)
pw = j["prewritten_paragraphs"]
chk("V-19", "prewritten paragraphs clean: whitelist ok, no forbidden hits, required phrases present; words 176/146/45",
    pw["conclusions"]["clean"] and pw["implications"]["clean"] and pw["abstract_conclusion"]["clean"]
    and pw["conclusions"]["words"] == 176 and pw["implications"]["words"] == 146
    and pw["abstract_conclusion"]["words"] == 45,
    (pw["conclusions"]["words"], pw["implications"]["words"], pw["abstract_conclusion"]["words"]))
chk("V-20", "OEM map 3 statements; cumulative assertions 258 (76+66+61+55)",
    len(j["oem_rejection_map"]["map"]) == 3
    and j["oem_rejection_map"]["cumulative_assertions"] == {"U1": 76, "U2": 66, "U3": 61, "U4": 55, "total": 258},
    j["oem_rejection_map"]["cumulative_assertions"])
chk("V-21", "U4 md 25,343 bytes 8d713c48; json 53,826 bytes 1a408bc3; script 65,005 bytes 88d43990",
    u4_md.stat().st_size == 25343 and sha(u4_md).startswith("8d713c48fc1a")
    and u4_json.stat().st_size == 53826 and sha(u4_json).startswith("1a408bc3ed94")
    and u4_py.stat().st_size == 65005 and sha(u4_py).startswith("88d439906603"),
    (u4_md.stat().st_size, sha(u4_md)[:12], u4_json.stat().st_size, sha(u4_json)[:12],
     u4_py.stat().st_size, sha(u4_py)[:12]))

# new-rule files
arg = STAGE3 / "论证链自检.md"
ai = STAGE3 / "AI使用记录.md"
chk("V-22", "论证链自检.md 33,975 bytes hash 72b48678", arg.stat().st_size == 33975 and sha(arg).startswith("72b48678c369"),
    (arg.stat().st_size, sha(arg)))
chk("V-23", "AI使用记录.md 17,605 bytes hash 25e3d96f", ai.stat().st_size == 17605 and sha(ai).startswith("25e3d96f7d51"),
    (ai.stat().st_size, sha(ai)))
argt = arg.read_text(encoding="utf-8")
ait = ai.read_text(encoding="utf-8")
for tok in ["新版手册已读（2026-12-30）", "一句话贡献", "核心结论—证据表", "假设是否预先锁定",
            "不利与阴性结果", "方法复现清单", "反防御性写作五问", "新版手册接入核对", "变更记录",
            "8d713c48", "1a408bc3", "88d43990", "55 项断言", "第③步 U4", "75.9", "5.38", "42.11"]:
    chk("V-24-" + tok[:6], "论证链自检 contains " + tok, tok in argt)
for tok in ["用途", "工具/模型/版本", "人工核验方式与结果", "披露声明", "责任", "Taylor & Francis",
            "DeepSeek Harness", "U4 结论强度校准与读者含义", "8d713c48", "1a408bc3", "55 项断言"]:
    chk("V-25-" + tok[:6], "AI使用记录 contains " + tok, tok in ait)
for name, t in [("upgrade_U4_claim_calibration_JAS.md", text(u4_md)), ("论证链自检.md", argt), ("AI使用记录.md", ait)]:
    chk("V-26-" + name[:4], name + " has no Chinese double em dash or full-width semicolon",
        "——" not in t and "；" not in t, (t.count("——"), t.count("；")))
    for priv in [ID_PHONE, ID_QQ]:
        chk("V-27-" + name[:4] + priv[:3], name + " avoids personal contact token " + priv[:3], priv not in t)

# gate logs
for stem, ai_rate, def_hits in [("U4_claim", "54.0", "防御性命中: 0"),
                                ("R07_u4_argument_chain", "49.4", "防御性命中: 3"),
                                ("R07_u4_ai_record", "53.1", "防御性命中: 0")]:
    wc = (LOGS / f"writing_check_{stem}.txt").read_text(encoding="utf-8-sig")
    gt = (LOGS / f"gate_text_{stem}.txt").read_text(encoding="utf-8-sig")
    wg = (LOGS / f"writing_gate_{stem}.txt").read_text(encoding="utf-8-sig")
    chk("V-30-" + stem, stem + " writing_check passed", "结论: 通过" in wc or "结论：通过" in wc)
    chk("V-31-" + stem, stem + " gate_text FAIL 0 WARN 0", "FAIL 0 / WARN 0" in gt)
    chk("V-32-" + stem, stem + " writing-gate PASS with AI rate " + ai_rate + " and " + def_hits,
        "判定: **PASS**" in wg and f"AI 率: {ai_rate}" in wg and def_hits in wg,
        [ln for ln in wg.splitlines() if "AI 率" in ln or "防御性" in ln or "判定" in ln])

# progress notes
pool = text(PIPE / "退稿处理任务池.md")
prog = text(PIPE / "退稿处理车道进度.md")
pool_lines = [ln for ln in pool.splitlines() if "2026-12-31 02:55" in ln]
chk("V-40", "task pool has exactly one 02:55 R-07 U4 bullet starting with new-manual-read note",
    len(pool_lines) == 1 and pool_lines[0].lstrip().startswith("- 2026-12-31 02:55 新版手册已读（2026-12-30）")
    and "第③步 U4" in pool_lines[0] and "R-07 保持未完成" in pool_lines[0], len(pool_lines))
prog_lines = [ln for ln in prog.splitlines() if ln.startswith("- 2026-12-31 02:55")]
chk("V-41", "lane progress has exactly one 02:55 line starting with new-manual-read note",
    len(prog_lines) == 1 and "新版手册已读（2026-12-30）" in prog_lines[0] and "R-07 第③步 U4" in prog_lines[0]
    and "未投稿未上锁" in prog_lines[0], len(prog_lines))
chk("V-42", "progress and task pool both mention U4 hashes and gate results",
    all(t in pool_lines[0] for t in ["8d713c48", "1a408bc3", "72b48678", "25e3d96f", "54.0", "49.4", "53.1", "258"])
    and all(t in prog_lines[0] for t in ["8d713c48", "1a408bc3", "72b48678", "25e3d96f", "54.0", "49.4", "53.1", "258"]))

# locks: no JAS locked, oemed-2026-111700 released
lock = json.loads((ROOT / "_ops" / "submission-locks.json").read_text(encoding="utf-8"))
locked_jas = []
for k, v in lock.get("locks", {}).items():
    if v.get("state") == "locked" and ("Journal of Applied Statistics" in json.dumps(v, ensure_ascii=False)):
        locked_jas.append(k)
chk("V-50", "no locked entry targets Journal of Applied Statistics", not locked_jas, locked_jas)
oem = [v for v in lock.get("locks", {}).values() if "oemed-2026-111700" in json.dumps(v, ensure_ascii=False)]
chk("V-51", "oemed-2026-111700 is released", bool(oem) and all(v.get("state") == "released" for v in oem),
    [v.get("state") for v in oem])

failed = [c for c in CHECKS if not c["ok"]]
res = {
    "unit": "verify R-07 step 3 U4",
    "generated_at": "2026-12-31",
    "status": "PASS" if not failed else "FAIL",
    "total": len(CHECKS),
    "passed": len(CHECKS) - len(failed),
    "failed": len(failed),
    "checks": CHECKS,
}
RESULT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
print(f"checks total={len(CHECKS)} passed={len(CHECKS)-len(failed)} failed={len(failed)} status={res['status']}")
if failed:
    for c in failed:
        print("FAILED:", c["id"], c["desc"], c["detail"])
    raise SystemExit(1)
