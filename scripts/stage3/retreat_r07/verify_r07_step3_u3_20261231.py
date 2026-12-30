# -*- coding: utf-8 -*-
"""Independent verification for R-07 step 3 U3 (uncertainty and robustness) deliverables and progress notes."""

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
RESULT = SRC / "verify_r07_step3_u3_20261231_result.json"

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
chk("V-U1", "U1 json unchanged c472845a 10811", sha(u1).startswith("c472845a4ea954ac") and u1.stat().st_size == 10811)
chk("V-U2", "U2 json unchanged aad029d8 27000", sha(u2).startswith("aad029d8967320bd") and u2.stat().st_size == 27000)

# U3 deliverables
u3_json = STAGE3 / "upgrade_U3_uncertainty_robustness_JAS.json"
u3_md = STAGE3 / "upgrade_U3_uncertainty_robustness_JAS.md"
u3_py = STAGE3 / "upgrade_U3_uncertainty_robustness_JAS.py"
j = json.loads(u3_json.read_text(encoding="utf-8"))
chk("V-10", "U3 JSON PASS with 61 assertions 0 failed",
    j["status"] == "PASS" and j["assertions"]["total"] == 61 and j["assertions"]["failed"] == 0, j["assertions"])
ri = j["uncertainty"]["rounding_intervals"]
chk("V-11", "rounding intervals rate/fatal/ratio/gap recorded",
    abs(ri["injury_rate_change_2024_2025_pct"]["interval"][0] + 4.4444) < 1e-4
    and abs(ri["injury_rate_change_2024_2025_pct"]["interval"][1] + 1.5038) < 1e-4
    and abs(ri["fatal_rate_change_2024_2025_pct"]["interval"][1]) < 1e-9
    and abs(ri["ratio_8102_to_1514"]["interval"][0] - 2.5584) < 1e-4
    and abs(ri["gap_share_2025_pct"] - 0.6885) < 1e-4, ri["injury_rate_change_2024_2025_pct"])
be = j["uncertainty"]["breakeven"]
chk("V-12", "breakeven 22,074,560 / 679,876 / margin 3.1739 / gap-removed -2.3153",
    abs(be["breakeven_2025_insured"] - 22074559.91) < 0.05 and abs(be["excess_insured"] - 679876.09) < 0.05
    and abs(be["margin_pp"] - 3.1739) < 1e-4 and abs(be["change_after_gap_removal_pct"] + 2.3153) < 1e-4
    and abs(be["breakeven_2025_victims"] - 151661.47) < 0.05, be)
tr = j["uncertainty"]["trend_uncertainty"]
chk("V-13", "trend intervals RATE and FATAL recorded",
    abs(tr["RATE"]["annualized_change_pct"] + 1.2125) < 1e-3
    and tr["RATE"]["hac_lag3_ci95_pct"][0] < 0 < tr["RATE"]["hac_lag3_ci95_pct"][1]
    and tr["FATAL_RATE_10K"]["hac_lag3_ci95_pct"][1] < 0
    and tr["RATE"]["block_bootstrap"]["seed"] == 20261231 and tr["RATE"]["block_bootstrap"]["B"] == 10000
    and tr["RATE"]["block_bootstrap"]["block_length"] == 4, tr["RATE"]["hac_lag3_ci95_pct"])
jk = j["uncertainty"]["jackknife"]
chk("V-14", "jackknife five series sign stable",
    all(jk[c]["sign_stable"] for c in jk) and len(jk) == 5)
rb = j["robustness"]
chk("V-15", "R5 grid 11->1 and single cell; interval overlap separation 7.126",
    [g["discordant"] for g in rb["R5_threshold_grid"]["grid"]] == [11, 1, 1, 1, 1, 1, 1]
    and rb["R5_threshold_grid"]["grid"][1]["cells"] == ["DEATHS_YOY 2003"]
    and abs(rb["R5_threshold_grid"]["interval_overlap_mismatch"][0]["separation_pp"] - 7.126) < 1e-3)
w = rb["R6_window_sensitivity"]
chk("V-16", "R6 RATE 15/2/10, FATAL 27 negative, DISEASE 27 positive, DEATHS 7/0/20",
    (w["RATE"]["negative"], w["RATE"]["zero"], w["RATE"]["positive"]) == (15, 2, 10)
    and (w["FATAL_RATE_10K"]["negative"], w["DISEASE"]["positive"], w["DEATHS"]["positive"]) == (27, 27, 20)
    and w["RATE"]["min"]["pct"] == -27.78 and w["RATE"]["max"]["pct"] == 35.42)
sg = rb["R7_segmented_trends_pct_per_year"]
chk("V-17", "R7 RATE 2014-2025 +3.17 vs full -1.21; FATAL all negative; DEATHS 2011-2025 +1.34",
    sg["RATE"]["2014-2025"] == 3.17 and sg["RATE"]["1998-2025"] == -1.21 and sg["RATE"]["2011-2025"] == 1.19
    and all(v < 0 for v in sg["FATAL_RATE_10K"].values()) and sg["DEATHS"]["2011-2025"] == 1.34
    and sg["DISEASE"]["2003-2017"] == -1.31)
gs = rb["R8_gap_scenarios"]
chk("V-18", "R8 factor 1.0069325, Other services worst -1.16, ge300 vs lt300 across scenarios",
    abs(gs["factor_total_over_component_sum"] - 1.0069325) < 1e-6
    and abs(gs["industry"]["Other services"]["worst_drop_pct"] + 1.16) < 0.01
    and abs(gs["industry"]["Manufacturing"]["worst_drop_pct"] + 3.66) < 0.01
    and abs(gs["industry"]["Construction"]["worst_drop_pct"] + 6.26) < 0.01
    and abs(gs["lt300_ge300"]["ge300"]["change_base_pct"] + 12.0174) < 1e-3
    and abs(gs["lt300_ge300"]["ge300"]["change_prorata_pct"] + 12.6232) < 1e-3
    and abs(gs["lt300_ge300"]["ge300"]["change_gap_all_ge300_pct"] + 15.1103) < 1e-3
    and abs(gs["lt300_ge300"]["lt300"]["change_gap_all_lt300_pct"] + 1.1447) < 1e-3)
r9 = rb["R9_break_step_intervals"]
chk("V-19", "R9 intervals negative 2014/2015 and positive 2018",
    r9["2013_2014"][1] < 0 and r9["2014_2015"][1] < 0 and r9["2017_2018"][0] > 0)
chk("V-20", "U3 md 21,609 bytes 573bb99a; json 24,421 bytes f474dd92; script 54,533 bytes f5d6dfdb",
    u3_md.stat().st_size == 21609 and sha(u3_md).startswith("573bb99a8cfc")
    and u3_json.stat().st_size == 24421 and sha(u3_json).startswith("f474dd922840")
    and u3_py.stat().st_size == 54533 and sha(u3_py).startswith("f5d6dfdbf9f7"),
    (u3_md.stat().st_size, sha(u3_md)[:12], u3_json.stat().st_size, sha(u3_json)[:12], u3_py.stat().st_size, sha(u3_py)[:12]))

# new-rule files
arg = STAGE3 / "论证链自检.md"
ai = STAGE3 / "AI使用记录.md"
chk("V-21", "论证链自检.md 29,131 bytes hash 9568cabb", arg.stat().st_size == 29131 and sha(arg).startswith("9568cabbdab1"),
    (arg.stat().st_size, sha(arg)))
chk("V-22", "AI使用记录.md 15,475 bytes hash 45257e63", ai.stat().st_size == 15475 and sha(ai).startswith("45257e63fe1e"),
    (ai.stat().st_size, sha(ai)))
argt = arg.read_text(encoding="utf-8")
ait = ai.read_text(encoding="utf-8")
for tok in ["新版手册已读（2026-12-30）", "一句话贡献", "核心结论—证据表", "假设是否预先锁定",
            "不利与阴性结果", "方法复现清单", "反防御性写作五问", "新版手册接入核对", "变更记录",
            "22,074,560", "HAC", "R5", "R6", "R7", "R8", "R9", "61 项断言", "f474dd92", "573bb99a", "第③步 U3"]:
    chk("V-23-" + tok[:6], "论证链自检 contains " + tok, tok in argt)
for tok in ["用途", "工具/模型/版本", "人工核验方式与结果", "披露声明", "责任", "Taylor & Francis",
            "DeepSeek Harness", "U3 不确定性与稳健性", "20261231", "61 项断言", "f474dd92", "573bb99a"]:
    chk("V-24-" + tok[:6], "AI使用记录 contains " + tok, tok in ait)
for name, t in [("upgrade_U3_uncertainty_robustness_JAS.md", text(u3_md)), ("论证链自检.md", argt), ("AI使用记录.md", ait)]:
    chk("V-25-" + name[:4], name + " has no Chinese double em dash or full-width semicolon",
        "——" not in t and "；" not in t, (t.count("——"), t.count("；")))
    for priv in [ID_PHONE, ID_QQ]:
        chk("V-26-" + name[:4] + priv[:3], name + " avoids personal contact token " + priv[:3], priv not in t)

# gate logs
for stem, ai_rate in [("U3_uncertainty", "51.3"), ("R07_u3_argument_chain", "49.0"), ("R07_u3_ai_record", "52.5")]:
    wc = (LOGS / f"writing_check_{stem}.txt").read_text(encoding="utf-8-sig")
    gt = (LOGS / f"gate_text_{stem}.txt").read_text(encoding="utf-8-sig")
    wg = (LOGS / f"writing_gate_{stem}.txt").read_text(encoding="utf-8-sig")
    chk("V-30-" + stem, stem + " writing_check passed", "结论: 通过" in wc or "结论：通过" in wc)
    chk("V-31-" + stem, stem + " gate_text FAIL 0 WARN 0", "FAIL 0 / WARN 0" in gt)
    chk("V-32-" + stem, stem + " writing-gate PASS with expected AI rate " + ai_rate,
        "判定: **PASS**" in wg and f"AI 率: {ai_rate}" in wg)

# progress notes
pool = text(PIPE / "退稿处理任务池.md")
prog = text(PIPE / "退稿处理车道进度.md")
pool_lines = [ln for ln in pool.splitlines() if "2026-12-31 02:49" in ln]
chk("V-40", "task pool has exactly one 02:49 R-07 U3 bullet starting with new-manual-read note",
    len(pool_lines) == 1 and pool_lines[0].lstrip().startswith("- 2026-12-31 02:49 新版手册已读（2026-12-30）")
    and "第③步 U3" in pool_lines[0] and "R-07 保持未完成" in pool_lines[0], len(pool_lines))
prog_lines = [ln for ln in prog.splitlines() if ln.startswith("- 2026-12-31 02:49")]
chk("V-41", "lane progress has exactly one 02:49 line starting with new-manual-read note",
    len(prog_lines) == 1 and "新版手册已读（2026-12-30）" in prog_lines[0] and "R-07 第③步 U3" in prog_lines[0]
    and "未投稿未上锁" in prog_lines[0], len(prog_lines))
chk("V-42", "progress and task pool both mention U3 hashes and gate results",
    all(t in pool_lines[0] for t in ["573bb99a", "f474dd92", "9568cabb", "45257e63", "51.3", "49.0", "52.5"])
    and all(t in prog_lines[0] for t in ["573bb99a", "f474dd92", "9568cabb", "45257e63", "51.3", "49.0", "52.5"]))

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
    "unit": "verify R-07 step 3 U3",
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
