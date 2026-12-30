# -*- coding: utf-8 -*-
"""Independent verification for R-07 step 3 U6 (JAS innovation re-assessment) deliverables and progress notes."""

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
RESULT = SRC / "verify_r07_step3_u6_20261231_result.json"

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
chk("V-01", "v0.6 unchanged 97e8f5f1... 36,528 bytes",
    sha(v06).startswith("97e8f5f1187ae7c5") and v06.stat().st_size == 36528,
    (v06.stat().st_size, sha(v06)[:16]))
s2 = STAGE2 / "stage2_kr_results.json"
chk("V-02", "stage2 results unchanged 1516cc86... 14,426 bytes",
    sha(s2).startswith("1516cc86d57a6868") and s2.stat().st_size == 14426)
for n, exp in {
    "kr_annual_1998_2025_panel.csv": "5411b82266dba353",
    "kr_industry_2025_2024_panel.csv": "d92781f5862475e1",
    "kr_size_2025_2024_panel.csv": "ce25a2354bf2a8fd",
}.items():
    chk("V-P-" + n[:6], n + " hash unchanged", sha(STAGE2 / n).startswith(exp))
u5_json = STAGE3 / "upgrade_U5_selfcitations_JAS.json"
chk("V-U5", "U5 json unchanged 8036385c 32,736 bytes",
    sha(u5_json).startswith("8036385c6409c735") and u5_json.stat().st_size == 32736)
rec = STAGE3 / "目标刊推荐_改投_JAS_20261231.md"
chk("V-REC", "target recommendation unchanged f5e0e00a 41,806 bytes",
    sha(rec).startswith("f5e0e00a6abf") and rec.stat().st_size == 41806)
for i, (name, pref, sz) in enumerate([
    ("upgrade_U1_framework_JAS.json", "c472845a", 10811),
    ("upgrade_U2_external_benchmark_JAS.json", "aad029d8", 27000),
    ("upgrade_U3_uncertainty_robustness_JAS.json", "f474dd92", 24421),
    ("upgrade_U4_claim_calibration_JAS.json", "1a408bc3", 53826),
]):
    p = STAGE3 / name
    chk(f"V-U{i+1}", f"{name} unchanged {pref} {sz} bytes",
        sha(p).startswith(pref) and p.stat().st_size == sz, (p.stat().st_size, sha(p)[:16]))

# archive and new assessment
bak = SRC / "创新性评估_v0.6_20261231.md"
chk("V-10", "old assessment archive 15,874 bytes 3c8c9f79",
    bak.exists() and bak.stat().st_size == 15874 and sha(bak).startswith("3c8c9f798addee4b"),
    (bak.stat().st_size if bak.exists() else None, sha(bak)[:16] if bak.exists() else None))
innov = STAGE3 / "创新性评估.md"
chk("V-11", "new assessment 22,677 bytes 909f5bba",
    innov.stat().st_size == 22677 and sha(innov).startswith("909f5bba9be2c173"),
    (innov.stat().st_size, sha(innov)[:16]))
it = text(innov)
for tok in ["研究空白", "贡献一句话", "最接近的 3 篇", "最笨合理基准对照", "38/40", "JAS",
            "实质自评：创新性 38/40", "旧版", "归档", "六算子", "R/D/C/B/M/L",
            "133", "132", "7.126", "0.094", "156,660", "22,074,560", "22,754,436",
            "ILOSTAT", "LFS", "394", "3,863", "359"]:
    chk("V-12-" + tok[:8], "new assessment contains " + tok, tok in it)
chk("V-13", "new assessment final line and four-element gate keywords",
    it.rstrip().endswith("实质自评：创新性 38/40")
    and all(w in it for w in ["研究空白", "贡献一句话", "最接近", "最笨", "基准"]))
chk("V-14", "new assessment no em dash / semicolon / >5 ellipsis / AI cliche",
    "——" not in it and "；" not in it and it.count("……") <= 5
    and not any(w in it for w in ["赋能", "抓手", "闭环", "范式", "深度融合", "值得注意的是",
                                   "综上所述", "某种意义上", "不难发现", "众所周知"]))
chk("V-15", "new assessment avoids personal contact tokens",
    all(t not in it for t in [ID_PHONE, ID_QQ, ID_HANDLE]))

# U6 artifacts
u6_json = STAGE3 / "upgrade_U6_innovation_JAS.json"
u6_md = STAGE3 / "upgrade_U6_innovation_JAS.md"
u6_py = STAGE3 / "upgrade_U6_innovation_JAS.py"
j = json.loads(u6_json.read_text(encoding="utf-8"))
chk("V-20", "U6 JSON PASS 45 assertions 0 failed",
    j["status"] == "PASS" and j["assertions"]["total"] == 45 and j["assertions"]["failed"] == 0,
    (j["status"], j["assertions"]["total"], j["assertions"]["failed"]))
chk("V-21", "U6 JSON scores 9/10/9/10 = 38, target min 36, cumulative 359",
    j["new_assessment"]["scores"] == {"研究空白与问题定位": 9, "贡献增量与测量口径": 10,
                                      "最接近 3 篇对比": 9, "最笨合理基准对照": 10}
    and j["new_assessment"]["total_score"] == 38 and j["new_assessment"]["target_min"] == 36
    and j["cumulative_assertions"]["total"] == 359 and j["cumulative_assertions"]["failed"] == 0,
    j["new_assessment"]["scores"])
chk("V-22", "U6 JSON records old archive hash and new assessment hash",
    j["archive_old_assessment"]["sha256"] == sha(bak)
    and j["new_assessment"]["sha256"] == sha(innov))
chk("V-23", "U6 artifacts sizes/hashes: py 50,189 5da10cee; json 11,287 7bc6f8f8; md 7,378 e0582901",
    u6_py.stat().st_size == 50189 and sha(u6_py).startswith("5da10cee895f5021")
    and u6_json.stat().st_size == 11287 and sha(u6_json).startswith("7bc6f8f85ba659ad")
    and u6_md.stat().st_size == 7378 and sha(u6_md).startswith("e0582901ef56d114"),
    (u6_py.stat().st_size, sha(u6_py)[:12], u6_json.stat().st_size, sha(u6_json)[:12],
     u6_md.stat().st_size, sha(u6_md)[:12]))
mt = text(u6_md)
for tok in ["新版手册已读（2026-12-30）", "U6", "38/40", "359", "133", "7.126", "156,660",
            "22,074,560", "394", "3,863", "JAS 英文升级稿"]:
    chk("V-24-" + tok[:8], "U6 summary md contains " + tok, tok in mt)
chk("V-25", "U6 summary md no em dash or semicolon", "——" not in mt and "；" not in mt)

# new-rule files
arg = STAGE3 / "论证链自检.md"
ai = STAGE3 / "AI使用记录.md"
chk("V-30", "论证链自检.md 41,821 bytes hash 8cc0c09e",
    arg.stat().st_size == 41821 and sha(arg).startswith("8cc0c09e0b4c2cad"),
    (arg.stat().st_size, sha(arg)[:16]))
chk("V-31", "AI使用记录.md 21,646 bytes hash 9b6b08de",
    ai.stat().st_size == 21646 and sha(ai).startswith("9b6b08de2a59810f"),
    (ai.stat().st_size, sha(ai)[:16]))
argt = text(arg)
ait = text(ai)
for tok in ["新版手册已读（2026-12-30）", "一句话贡献", "核心结论—证据表", "假设是否预先锁定",
            "不利与阴性结果", "方法复现清单", "反防御性写作五问", "新版手册接入核对", "变更记录",
            "909f5bba", "e0582901", "7bc6f8f8", "5da10cee", "45 项断言", "第③步 U6",
            "38/40", "359"]:
    chk("V-32-" + tok[:8], "论证链自检 contains " + tok, tok in argt)
for tok in ["用途", "工具/模型/版本", "人工核验方式与结果", "披露声明", "责任", "Taylor & Francis",
            "DeepSeek Harness", "U6 JAS 改投版创新性重评", "909f5bba", "7bc6f8f8", "45 项断言"]:
    chk("V-33-" + tok[:8], "AI使用记录 contains " + tok, tok in ait)
for name, t in [("创新性评估.md", it), ("upgrade_U6_innovation_JAS.md", mt),
                ("论证链自检.md", argt), ("AI使用记录.md", ait)]:
    chk("V-34-" + name[:4], name + " has no Chinese em dash or full-width semicolon",
        "——" not in t and "；" not in t, (t.count("——"), t.count("；")))
    for priv in [ID_PHONE, ID_QQ]:
        chk("V-35-" + name[:4] + priv[:3], name + " avoids personal contact token " + priv[:3], priv not in t)

# gate logs
for stem, expect_ai, expect_def, exp_pass in [
    ("U6_innovation", "45.4", "防御性命中: 0", True),
    ("U6_summary", "54.2", "防御性命中: 0", True),
    ("R07_u6_argument_chain", "50.4", "防御性命中: 3", True),
    ("R07_u6_ai_record", "54.2", "防御性命中: 0", True),
]:
    wc = (LOGS / f"writing_check_{stem}.txt").read_text(encoding="utf-8-sig")
    gt = (LOGS / f"gate_text_{stem}.txt").read_text(encoding="utf-8-sig")
    wg = (LOGS / f"writing_gate_{stem}.txt").read_text(encoding="utf-8-sig")
    chk("V-40-" + stem, stem + " writing_check passed",
        "结论: 通过" in wc or "结论：通过" in wc, wc[:80])
    chk("V-41-" + stem, stem + " gate_text FAIL 0 WARN 0", "FAIL 0 / WARN 0" in gt)
    chk("V-42-" + stem, stem + " writing-gate PASS AI " + expect_ai + " " + expect_def,
        "判定: **PASS**" in wg and f"AI 率: {expect_ai}" in wg and expect_def in wg,
        [ln for ln in wg.splitlines() if "AI 率" in ln or "防御性" in ln or "判定" in ln])

# quality gate report
qg = STAGE3 / "Quality_gate_report.md"
qgt = text(qg)
chk("V-45", "paper_quality_gate report PASS 100/100 with innovation 40/40",
    "PASS" in qgt and "100/100" in qgt and "创新性：40/40" in qgt, qgt[:200])

# progress notes
pool = text(PIPE / "退稿处理任务池.md")
prog = text(PIPE / "退稿处理车道进度.md")
pool_lines = [ln for ln in pool.splitlines() if "2026-12-31 03:12" in ln]
chk("V-50", "task pool has exactly one 03:12 R-07 U6 bullet starting with new-manual-read note",
    len(pool_lines) == 1 and pool_lines[0].lstrip().startswith("- 2026-12-31 03:12 新版手册已读（2026-12-30）")
    and "第③步 U6" in pool_lines[0] and "R-07 保持未完成" in pool_lines[0], len(pool_lines))
prog_lines = [ln for ln in prog.splitlines() if ln.startswith("- 2026-12-31 03:12")]
chk("V-51", "lane progress has exactly one 03:12 line starting with new-manual-read note",
    len(prog_lines) == 1 and "新版手册已读（2026-12-30）" in prog_lines[0]
    and "R-07 第③步 U6" in prog_lines[0] and "未投稿未上锁" in prog_lines[0], len(prog_lines))
chk("V-52", "progress and task pool both mention U6 hashes and gate results and 45/359/38",
    all(t in pool_lines[0] for t in ["909f5bba", "e0582901", "7bc6f8f8", "5da10cee", "8cc0c09e",
                                      "9b6b08de", "45.4", "54.2", "50.4", "45 项断言", "359", "38/40"])
    and all(t in prog_lines[0] for t in ["909f5bba", "e0582901", "7bc6f8f8", "5da10cee", "8cc0c09e",
                                          "9b6b08de", "45.4", "54.2", "50.4", "45 项断言", "359", "38/40"]))

# locks: no JAS locked, oemed-2026-111700 released
lock = json.loads((ROOT / "_ops" / "submission-locks.json").read_text(encoding="utf-8"))
locked_jas = []
for k, v in lock.get("locks", {}).items():
    if v.get("state") == "locked" and ("Journal of Applied Statistics" in json.dumps(v, ensure_ascii=False)):
        locked_jas.append(k)
chk("V-60", "no locked entry targets Journal of Applied Statistics", not locked_jas, locked_jas)
oem = [v for v in lock.get("locks", {}).values() if "oemed-2026-111700" in json.dumps(v, ensure_ascii=False)]
chk("V-61", "oemed-2026-111700 is released", bool(oem) and all(v.get("state") == "released" for v in oem),
    [v.get("state") for v in oem])

failed = [c for c in CHECKS if not c["ok"]]
res = {
    "unit": "verify R-07 step 3 U6",
    "generated_at": "2026-12-31",
    "status": "PASS" if not failed else "FAIL",
    "total": len(CHECKS),
    "passed": len(CHECKS) - len(failed),
    "failed": len(failed),
    "checks": CHECKS,
}
RESULT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("RESULT:", res["status"], "total", res["total"], "passed", res["passed"], "failed", res["failed"])
for c in failed:
    print("FAIL:", c["id"], c["desc"], c["detail"])
if failed:
    raise SystemExit(1)
