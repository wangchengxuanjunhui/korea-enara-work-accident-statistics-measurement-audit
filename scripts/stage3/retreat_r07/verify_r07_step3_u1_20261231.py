# -*- coding: utf-8 -*-
"""Independent verification for R-07 step 3 U1 deliverables and progress notes."""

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
RESULT = SRC / "verify_r07_step3_u1_20261231_result.json"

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

# U1 deliverables
u1_json = STAGE3 / "upgrade_U1_framework_JAS.json"
u1_md = STAGE3 / "upgrade_U1_framework_JAS.md"
u1_py = STAGE3 / "upgrade_U1_framework_JAS.py"
j = json.loads(u1_json.read_text(encoding="utf-8"))
chk("V-10", "U1 JSON status PASS with 76 assertions and 0 failed",
    j["status"] == "PASS" and j["assertions"]["total"] == 76 and j["assertions"]["failed"] == 0,
    j["assertions"])
chk("V-11", "U1 JSON operator R has 133 cells, 132 consistent, 1 flag DEATHS 2003",
    j["operator_R"]["recomputable_cells"] == 133 and j["operator_R"]["consistent_cells"] == 132
    and j["operator_R"]["flagged_cells"] == 1 and j["operator_R"]["flag"]["series"] == "DEATHS"
    and j["operator_R"]["flag"]["year"] == 2003)
chk("V-12", "U1 JSON separation 7.126 and bound 0.094",
    abs(j["operator_R"]["flag"]["separation_pp"] - 7.125676713) < 1e-6
    and abs(j["operator_R"]["flag"]["admissible_bound_pp"] - 0.093866820) < 1e-6)
d = j["operator_D"]["y2024_2025"]
chk("V-13", "U1 D values 3.0531, -5.8620, -2.9879 and residual <1e-12",
    abs(d["victim_effect_pct"] - 3.053141044) < 1e-6 and abs(d["denominator_effect_pct"] + 5.862048174) < 1e-6
    and abs(d["net_change_pct"] + 2.987883729) < 1e-6
    and d["multiplicative_identity_residual"] < 1e-12 and abs(d["share_denominator"] - 1.991438617) < 1e-6)
c = j["operator_C"]
chk("V-14", "U1 C gap 156660, g 0.6885%, bias factor 1.0069325, component change -2.3153%",
    c["gap_2025_industry"] == 156660 and c["gap_2025_size"] == 156660 and c["gap_2024_industry"] == 0
    and abs(c["g_2025_pct"] - 0.688481138) < 1e-6
    and abs(c["change_ratio_factor"] - 1.0069325406) < 1e-9
    and abs(c["change_component_pct"] + 2.315343292) < 1e-6)
b = j["operator_B"]
chk("V-15", "U1 B concordance 2014 -1, 2015 +1, 2018 -1",
    b["2014"]["sign_concordance_rate"] == -1 and b["2015"]["sign_concordance_rate"] == 1
    and b["2018"]["sign_concordance_victims"] == -1)
m = j["operator_M"]
chk("V-16", "U1 M ratio 2.577982 = 1+1376/872 and printed bounds contain exact",
    abs(m["ratio_exact"] - 2.577981651) < 1e-6 and abs(m["ratio_exact"] - (1 + m["disease_to_accident_ratio"])) < 1e-12
    and m["ratio_rounding_lo"] < m["ratio_exact"] < m["ratio_rounding_hi"])
l = j["operator_L"]
chk("V-17", "U1 L Q3 values and dates 2026-12-09 / 2026-09-16",
    l["q3"]["rate"] == 0.5 and l["q3"]["victims"] == 118028 and l["q3"]["deaths"] == 1564
    and l["q3"]["accident_deaths"] == 584 and l["q3_release"] == "2026-12-09")
chk("V-18", "U1 md hash f50a8a4c and 18,139 bytes",
    u1_md.stat().st_size == 18139 and sha(u1_md).startswith("f50a8a4c79f5c59f"), (u1_md.stat().st_size, sha(u1_md)))
chk("V-19", "U1 script hash a957b202 and JSON hash c472845a",
    sha(u1_py).startswith("a957b202") and sha(u1_json).startswith("c472845a"))

# New-rule files
arg = STAGE3 / "论证链自检.md"
ai = STAGE3 / "AI使用记录.md"
chk("V-20", "论证链自检.md hash 635b5497 and 18,507 bytes",
    arg.stat().st_size == 18507 and sha(arg).startswith("635b549776440d15"), (arg.stat().st_size, sha(arg)))
chk("V-21", "AI使用记录.md hash 94ce3d77 and 10,860 bytes",
    ai.stat().st_size == 10860 and sha(ai).startswith("94ce3d775daa779c"), (ai.stat().st_size, sha(ai)))
argt = arg.read_text(encoding="utf-8")
ait = ai.read_text(encoding="utf-8")
for tok in ["新版手册已读（2026-12-30）", "一句话贡献", "核心结论—证据表", "假设是否预先锁定",
            "不利与阴性结果", "方法复现清单", "反防御性写作五问", "新版手册接入核对", "变更记录",
            "7.126", "156,660", "1.0069325", "2.577982", "JAS", "U2 外部独立官方基准对照"]:
    chk("V-22-" + tok[:4], "论证链自检 contains " + tok, tok in argt)
for tok in ["用途", "工具/模型/版本", "人工核验方式与结果", "披露声明", "责任", "Taylor & Francis",
            "DeepSeek Harness", "76 项断言", ("作者 " + ID_AUTHOR_FULL), "阶段 6"]:
    chk("V-23-" + tok[:4], "AI使用记录 contains " + tok, tok in ait)
for name, t in [("upgrade_U1_framework_JAS.md", text(u1_md)), ("论证链自检.md", argt), ("AI使用记录.md", ait)]:
    chk("V-24-" + name[:4], name + " has no Chinese double em dash or full-width semicolon",
        "——" not in t and "；" not in t, (t.count("——"), t.count("；")))
    for priv in [ID_PHONE, ID_QQ]:
        chk("V-25-" + name[:4] + priv[:3], name + " avoids personal contact token " + priv[:3], priv not in t)

# gate logs
for stem, ai_rate in [("U1_framework", "49.4"), ("R07_argument_chain", "49.2"), ("R07_ai_record", "51.2")]:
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
pool_lines = [ln for ln in pool.splitlines() if "2026-12-31 02:36" in ln]
chk("V-40", "task pool has exactly one 02:36 R-07 U1 bullet starting with new-manual-read note",
    len(pool_lines) == 1 and pool_lines[0].lstrip().startswith("- 2026-12-31 02:36 新版手册已读（2026-12-30）")
    and "第③步 U1" in pool_lines[0] and "R-07 保持未完成" in pool_lines[0],
    len(pool_lines))
prog_lines = [ln for ln in prog.splitlines() if ln.startswith("- 2026-12-31 02:36")]
chk("V-41", "lane progress has exactly one 02:36 line starting with new-manual-read note",
    len(prog_lines) == 1 and "新版手册已读（2026-12-30）" in prog_lines[0] and "R-07 第③步 U1" in prog_lines[0]
    and "未投稿未上锁" in prog_lines[0], len(prog_lines))
chk("V-42", "progress and task pool both mention U1 hashes and gate results",
    "f50a8a4c" in pool_lines[0] and "635b5497" in pool_lines[0] and "94ce3d77" in pool_lines[0]
    and "49.4" in pool_lines[0] and "49.2" in pool_lines[0] and "51.2" in pool_lines[0]
    and "f50a8a4c" in prog_lines[0] and "49.4" in prog_lines[0])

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
    "unit": "verify R-07 step 3 U1",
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
    raise SystemExit(1)
