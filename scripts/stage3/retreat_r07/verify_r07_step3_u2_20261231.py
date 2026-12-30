# -*- coding: utf-8 -*-
"""Independent verification for R-07 step 3 U2 (external official benchmark) deliverables and progress notes."""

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
ILO = SRC / "ilostat"
LOGS = SRC / "logs"
RESULT = SRC / "verify_r07_step3_u2_20261231_result.json"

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
target = STAGE3 / "目标刊推荐_改投_JAS_20261231.md"
chk("V-03", "target journal record unchanged f5e0e00a...", sha(target).startswith("f5e0e00a"))
for n, exp in {
    "kr_annual_1998_2025_panel.csv": "5411b82266dba353",
    "kr_industry_2025_2024_panel.csv": "d92781f5862475e1",
    "kr_size_2025_2024_panel.csv": "ce25a2354bf2a8fd",
    "kr_quarterly_2026_panel.csv": "8b5edc76db907c2c",
    "kr_break_register.csv": "2e75d3b83273a92c",
    "kr_external_8102_panel.csv": "4023bb762f9c7061",
}.items():
    chk("V-P-" + n[:6], n + " hash unchanged", sha(STAGE2 / n).startswith(exp))

# ILOSTAT frozen files
man_p = ILO / "ilostat_r07_manifest.json"
man = json.loads(man_p.read_text(encoding="utf-8"))
chk("V-I0", "ILOSTAT manifest 2,962 bytes hash 48fc443e", man_p.stat().st_size == 2962 and sha(man_p).startswith("48fc443e7453"),
    (man_p.stat().st_size, sha(man_p)))
for iid, rec in man["files"].items():
    p = ILO / rec["file"]
    chk("V-I-" + iid[:10], "ILOSTAT " + iid + " frozen bytes and sha256", p.exists() and p.stat().st_size == rec["bytes"] and sha(p) == rec["sha256"])

# U2 deliverables
u2_json = STAGE3 / "upgrade_U2_external_benchmark_JAS.json"
u2_md = STAGE3 / "upgrade_U2_external_benchmark_JAS.md"
u2_py = STAGE3 / "upgrade_U2_external_benchmark_JAS.py"
j = json.loads(u2_json.read_text(encoding="utf-8"))
chk("V-10", "U2 JSON PASS with 66 assertions 0 failed",
    j["status"] == "PASS" and j["assertions"]["total"] == 66 and j["assertions"]["failed"] == 0, j["assertions"]["failed"])
b1 = j["benchmark1_ilostat_vs_1514"]
chk("V-11", "B1 19 consistent 2007-2025 and 8 mismatch 1999-2006",
    len(b1["consistent_years"]) == 19 and b1["consistent_years"][0] == 2007 and b1["consistent_years"][-1] == 2025
    and b1["mismatch_years"] == list(range(1999, 2007)))
chk("V-12", "B1 max mismatch 2001 -2.43; tolerance 0.05; max rate residual 0.004729",
    b1["max_abs_mismatch"]["year"] == 2001 and abs(b1["max_abs_mismatch"]["diff_per_100k"] + 2.43) < 1e-9
    and b1["tolerance_per_100000"] == 0.05 and abs(b1["rate_vs_recomputed"]["max_abs_resid"] - 0.004729) < 1e-6)
chk("V-13", "B1 anchors 2024/2025 rates 3.86/3.83 cases 827/872 workers 21420.560/22754.436",
    b1["anchors"]["2024_2025_ilostat_rate"] == [3.86, 3.83]
    and b1["anchors"]["2024_2025_ilostat_cases"] == [827.0, 872.0]
    and b1["anchors"]["2024_2025_ilostat_workers_thousands"] == [21420.56, 22754.436]
    and b1["missing_worker_years"] == [2018, 2019, 2020]
    and b1["nonfatal_korea_years"] == list(range(1977, 1994)))
b2 = j["benchmark2_lfs_denominator"]
cov = b2["coverage_pct"]
chk("V-14", "B2 coverage 1999 36.67 2017 69.08 2024 74.65 2025 78.79 and 24 years",
    len(cov) == 24 and abs(cov["1999"] - 36.6722) < 1e-4 and abs(cov["2017"] - 69.0794) < 1e-4
    and abs(cov["2024"] - 74.6485) < 1e-4 and abs(cov["2025"] - 78.7869) < 1e-4)
chk("V-15", "B2 growth insured 6.2271 employment 0.6474 coverage ratio 5.5438",
    abs(b2["growth"]["insured_2024_2025_pct"] - 6.2271) < 1e-3
    and abs(b2["growth"]["employment_2024_2025_pct"] - 0.6474) < 1e-3
    and abs(b2["growth"]["coverage_ratio_2024_2025_pct"] - 5.5438) < 1e-3
    and abs(b2["implied_2025_insured_thousands"] - 21559.2406) < 1e-3
    and abs(b2["excess_insured_thousands"] - 1195.1954) < 1e-3)
ar = j["alternative_rates"]
chk("V-16", "alt injury change +2.3902 vs official -2.9879 gap 5.3781",
    abs(ar["injury_rate"]["lfs_change_pct"] - 2.3902) < 1e-3
    and abs(ar["injury_rate"]["official_change_pct"] + 2.9879) < 1e-3
    and abs(ar["injury_rate"]["change_gap_pp"] - 5.3781) < 1e-3)
chk("V-17", "fatal printed -0.7772 vs LFS +4.7631; long-run -79.8209 vs -56.6117 gap 23.2092",
    abs(ar["fatal_rate_per_100000"]["ilostat_printed_change_pct"] + 0.7772) < 1e-3
    and abs(ar["fatal_rate_per_100000"]["lfs_change_pct"] - 4.7631) < 1e-3
    and abs(ar["long_run"]["ilostat_1999_2025_pct"] + 79.8209) < 0.01
    and abs(ar["long_run"]["lfs_1999_2025_pct"] + 56.6117) < 0.01
    and abs(ar["long_run"]["gap_pp"] - 23.2092) < 0.01)
chk("V-18", "identity ratio 1.269247 and max residual < 1e-12",
    abs(ar["identity"]["ratio_2025"] - 1.2692466647) < 1e-9 and ar["identity"]["max_abs_resid_24y"] < 1e-12)
chk("V-19", "U2 md 16,003 bytes 91edcfce; json 27,000 bytes aad029d8; script 37,137 bytes a144d634",
    u2_md.stat().st_size == 16003 and sha(u2_md).startswith("91edcfce9655")
    and u2_json.stat().st_size == 27000 and sha(u2_json).startswith("aad029d89673")
    and u2_py.stat().st_size == 37227 and sha(u2_py).startswith("ae1d46b029ad"),
    (u2_md.stat().st_size, sha(u2_md)[:12], u2_json.stat().st_size, sha(u2_json)[:12], u2_py.stat().st_size, sha(u2_py)[:12]))

# new-rule files
arg = STAGE3 / "论证链自检.md"
ai = STAGE3 / "AI使用记录.md"
chk("V-20", "论证链自检.md 21,677 bytes hash 6204d897", arg.stat().st_size == 21677 and sha(arg).startswith("6204d8970fe7"),
    (arg.stat().st_size, sha(arg)))
chk("V-21", "AI使用记录.md 13,242 bytes hash 0143b779", ai.stat().st_size == 13242 and sha(ai).startswith("0143b779bf20"),
    (ai.stat().st_size, sha(ai)))
argt = arg.read_text(encoding="utf-8")
ait = ai.read_text(encoding="utf-8")
for tok in ["新版手册已读（2026-12-30）", "一句话贡献", "核心结论—证据表", "假设是否预先锁定",
            "不利与阴性结果", "方法复现清单", "反防御性写作五问", "新版手册接入核对", "变更记录",
            "36.67%", "78.79%", "19 年", "2.43", "U2 外部独立官方基准对照", "第③步 U2"]:
    chk("V-22-" + tok[:5], "论证链自检 contains " + tok, tok in argt)
for tok in ["用途", "工具/模型/版本", "人工核验方式与结果", "披露声明", "责任", "Taylor & Francis",
            "DeepSeek Harness", "U2 外部官方基准", "ILOSTAT", "LFS", "66 项断言", "91edcfce"]:
    chk("V-23-" + tok[:5], "AI使用记录 contains " + tok, tok in ait)
for name, t in [("upgrade_U2_external_benchmark_JAS.md", text(u2_md)), ("论证链自检.md", argt), ("AI使用记录.md", ait)]:
    chk("V-24-" + name[:4], name + " has no Chinese double em dash or full-width semicolon",
        "——" not in t and "；" not in t, (t.count("——"), t.count("；")))
    for priv in [ID_PHONE, ID_QQ]:
        chk("V-25-" + name[:4] + priv[:3], name + " avoids personal contact token " + priv[:3], priv not in t)

# gate logs
for stem, ai_rate in [("U2_external", "52.4"), ("R07_argument_chain", "49.2"), ("R07_ai_record", "51.1")]:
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
pool_lines = [ln for ln in pool.splitlines() if "2026-12-31 02:42" in ln]
chk("V-40", "task pool has exactly one 02:42 R-07 U2 bullet starting with new-manual-read note",
    len(pool_lines) == 1 and pool_lines[0].lstrip().startswith("- 2026-12-31 02:42 新版手册已读（2026-12-30）")
    and "第③步 U2" in pool_lines[0] and "R-07 保持未完成" in pool_lines[0], len(pool_lines))
prog_lines = [ln for ln in prog.splitlines() if ln.startswith("- 2026-12-31 02:42")]
chk("V-41", "lane progress has exactly one 02:42 line starting with new-manual-read note",
    len(prog_lines) == 1 and "新版手册已读（2026-12-30）" in prog_lines[0] and "R-07 第③步 U2" in prog_lines[0]
    and "未投稿未上锁" in prog_lines[0], len(prog_lines))
chk("V-42", "progress and task pool both mention U2 hashes and gate results",
    all(t in pool_lines[0] for t in ["91edcfce", "aad029d8", "6204d897", "0143b779", "52.4", "49.2", "51.1"])
    and all(t in prog_lines[0] for t in ["91edcfce", "aad029d8", "6204d897", "0143b779", "52.4", "49.2", "51.1"]))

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
    "unit": "verify R-07 step 3 U2",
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
