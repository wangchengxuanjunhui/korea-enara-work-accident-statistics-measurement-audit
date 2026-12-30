# -*- coding: utf-8 -*-
"""Independent verification for R-07 step 3 U8 (STROBE v1 and supplementary tables S1-S6) deliverables, gates and progress notes."""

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

import datetime
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
STAGE3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
STAGE2 = PIPE / "阶段2-B-韩国工作事故统计测量审计"
SRC = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = SRC / "logs"
RESULT = SRC / "verify_r07_step3_u8_20261231_result.json"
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
    sha(v06).startswith("97e8f5f1187ae7c5") and v06.stat().st_size == 36528)
s2 = STAGE2 / "stage2_kr_results.json"
chk("V-02", "stage2 results unchanged 1516cc86... 14,426 bytes",
    sha(s2).startswith("1516cc86d57a6868") and s2.stat().st_size == 14426)
for i, (fn, pref, sz) in enumerate([
    ("upgrade_U1_framework_JAS.json", "c472845a", 10811),
    ("upgrade_U2_external_benchmark_JAS.json", "aad029d8", 27000),
    ("upgrade_U3_uncertainty_robustness_JAS.json", "f474dd92", 24421),
    ("upgrade_U4_claim_calibration_JAS.json", "1a408bc3", 53826),
    ("upgrade_U5_selfcitations_JAS.json", "8036385c", 32736),
    ("upgrade_U6_innovation_JAS.json", "7bc6f8f8", 11287),
    ("upgrade_U7_assembly_v1_JAS.md", "4f45f99f", 8104),
    ("创新性评估.md", "909f5bba", 22677),
    ("目标刊推荐_改投_JAS_20261231.md", "f5e0e00a", 41806),
]):
    p = STAGE3 / fn
    chk(f"V-U{i}", f"{fn} unchanged {pref} {sz} bytes",
        sha(p).startswith(pref) and p.stat().st_size == sz, (p.stat().st_size, sha(p)[:16]))

ms = STAGE3 / "Manuscript_en_v1_JAS.md"
chk("M-01", "Manuscript_en_v1_JAS.md 65,108 bytes sha 87c6925b 319 lines",
    ms.exists() and ms.stat().st_size == 65108 and sha(ms).startswith("87c6925be3c6f062")
    and len(text(ms).splitlines()) == 319)
mt = text(ms)

# new deliverables
strobe = STAGE3 / "STROBE_checklist_en_v1_JAS.md"
supp = STAGE3 / "Supplementary_Tables_S1_S6_Korea_JAS.md"
summ = STAGE3 / "upgrade_U8_strobe_supp_v1_JAS.md"
arg = STAGE3 / "论证链自检.md"
ai = STAGE3 / "AI使用记录.md"
for cid, p, pref, sz in [
    ("D-01", strobe, "447a64a219d4a926", 15524),
    ("D-02", supp, "6e6bc37d402ab042", 28000),
    ("D-03", summ, "a8c05ade55470a14", 7460),
    ("D-04", arg, "8b0138c042cdba5a", 53484),
    ("D-05", ai, "08e83eeb3a6eb420", 26708),
]:
    chk(cid, f"{p.name} {sz} bytes sha {pref}",
        p.exists() and p.stat().st_size == sz and sha(p).startswith(pref),
        (p.stat().st_size if p.exists() else None, sha(p)[:16] if p.exists() else None))

st = text(strobe)
sp = text(supp)
chk("S-01", "STROBE has 34 item rows and 33 Reported / 1 N/A",
    sum(1 for l in st.splitlines() if l.startswith("| ") and "|---" not in l) == 35
    and st.count("| Reported |") == 33 and st.count("| Not applicable |") == 1
    and st.count("| Partial |") == 0)
chk("S-02", "STROBE coverage 33/33 (100%) and 33/34 (97.1%) and manuscript hash",
    "33/33 (100%)" in st and "33/34 (97.1%)" in st and "87c6925be3c6f062" in st)
chk("S-03", "STROBE item ids run from 1a to 22 without gaps",
    all(f"| {i} |" in st for i in ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
                                    "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b", "14c",
                                    "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]))
chk("S-04", "STROBE anchors all within 1..319 and spot lines match",
    max(int(x) for x in re.findall(r"line[s]? (?:(\d+)|\d+-(\d+))", st) for x in x if x) <= 319
    and "Title (line 1)" in st and "Abstract (line 5)" in st and "Introduction, paragraph 6 (line 21)" in st
    and "Methods, Study design and reporting (lines 25-27)" in st
    and "Discussion, Limitations (lines 167-169)" in st and "Declarations, Funding (line 179)" in st)
chk("S-05", "STROBE has no workflow residue or identity tokens",
    all(x not in st for x in ["v0.6", "OEM", "R-07", "Gate B", ID_COAUTHOR, ID_EMAIL_DOMAIN, "TODO", "——", "；"]))
chk("S-06", "Supplementary Tables S1-S6 each appear once",
    all(sp.count(f"## Supplementary Table S{i}.") == 1 for i in range(1, 7)))
chk("S-07", "S1 has 28 year rows and 2002 blanks preserved",
    all(f"| {y} |" in sp for y in range(1998, 2026)) and "| 2002 | 0.77 | 0.0 | 0.92 | -5.2 | 1.14 |  | 2605 |  | 5417 | -4.2 |" in sp)
chk("S-08", "S4 Panel A has 10 windows and Panel B has 27 start years",
    all(x in sp for x in ["1998-2025", "1998-2003", "2003-2017", "2017-2025", "2002-2025", "2010-2025", "2011-2025", "2015-2025", "2017-2024", "2019-2022"])
    and "| 1998 | -4.41% | 2007 | -9.72% | 2016 | +32.65% |" in sp
    and "| 2003 | -27.78% | 2012 | +10.17% | 2021 | +3.17% |" in sp
    and "| 2024 | -2.99% |" in sp)
chk("S-09", "S5 has 27 comparison years and 24 recomputation years",
    all(f"| {y} |" in sp for y in range(1999, 2026)) and "1.96 | 19.6 | 18.98 | -0.62 | No" in sp
    and "| 2025 | 0.38 | 3.8 | 3.83 | +0.03 | Yes |" in sp
    and "0.46 | 4.6 | 4.65 | +0.05 | Yes" in sp
    and "| 2018 |" not in sp.split("### Panel B. ILOSTAT printed rate")[1].split("### Panel C.")[0])
chk("S-10", "S6 panels A-G present and no residue or Chinese punctuation",
    all(f"### Panel {x}" in sp for x in "ABCDEFG")
    and all(x not in sp for x in ["v0.6", "OEM", "R-07", "Gate B", "TODO", "——", "；", "……"]))
chk("S-11", "key S5/S6 values present and consistent with U2/U3",
    all(x in sp for x in ["36.67%", "78.79%", "42.11", "0.004729", "22,597,776", "22,754,436", "156,660",
                          "1.0069325", "+2.39%", "-2.99%", "5.38", "5.54", "[2.5584, 2.6533]",
                          "22,074,560", "151,661.47", "1.269247", "0.6885%", "[10.31, 14.74]",
                          "-94.61", "-96.19", "-15.11", "287.86", "-82.65"]))

# build result
br = json.loads(text(SRC / "build_u8_strobe_supp_v1_result.json"))
chk("B-01", "build_u8 result PASS 108/108",
    br["status"] == "PASS" and br["assertions"]["total"] == 108 and br["assertions"]["failed"] == 0
    and br["assertions"]["passed"] == 108, br["assertions"])
chk("B-02", "build result hashes match files",
    br["outputs"]["strobe"]["sha256"] == sha(strobe) and br["outputs"]["supplementary"]["sha256"] == sha(supp)
    and br["manuscript"]["sha256"] == sha(ms))

# gate logs
for nm, f, must in [
    ("STROBE v1 writing_check", "writing_check_STROBE_v1.txt", ["结论: 通过"]),
    ("STROBE v1 gate_text", "gate_text_STROBE_v1.txt", ["FAIL 0 / WARN 0"]),
    ("STROBE v1 writing-gate", "writing_gate_STROBE_v1.txt", ["判定: **PASS_WITH_WARN**", "AI 率: 60.7", "AI 腔命中: 0"]),
    ("S1-S6 writing_check", "writing_check_S1_S6.txt", ["结论: 通过"]),
    ("S1-S6 gate_text", "gate_text_S1_S6.txt", ["FAIL 0 / WARN 0"]),
    ("S1-S6 writing-gate", "writing_gate_S1_S6.txt", ["判定: **PASS_WITH_WARN**", "AI 率: 65.3", "AI 腔命中: 0"]),
    ("U8 summary writing_check", "writing_check_U8_summary.txt", ["结论: 通过"]),
    ("U8 summary gate_text", "gate_text_U8_summary.txt", ["FAIL 0 / WARN 0"]),
    ("U8 summary writing-gate", "writing_gate_U8_summary.txt", ["判定: **PASS**", "AI 率: 52.5", "AI 腔命中: 0"]),
    ("argument chain writing_check", "writing_check_R07_u8_argument_chain.txt", ["结论: 通过"]),
    ("argument chain gate_text", "gate_text_R07_u8_argument_chain.txt", ["FAIL 0 / WARN 0"]),
    ("argument chain writing-gate", "writing_gate_R07_u8_argument_chain.txt", ["判定: **PASS_WITH_WARN**", "AI 腔命中: 0"]),
    ("AI record writing_check", "writing_check_R07_u8_ai_record.txt", ["结论: 通过"]),
    ("AI record gate_text", "gate_text_R07_u8_ai_record.txt", ["FAIL 0 / WARN 0"]),
    ("AI record writing-gate", "writing_gate_R07_u8_ai_record.txt", ["判定: **PASS**", "AI 腔命中: 0"]),
]:
    p = LOGS / f
    ok = p.exists() and all(m in p.read_text(encoding="utf-8-sig") for m in must)
    chk("G-" + nm[:20], nm + " log passed", ok, f)

# records
at = text(arg)
ait = text(ai)
chk("R-01", "argument chain has U8 row, assumption, limitation, method and change log",
    all(x in at for x in ["STROBE v1 与补充表 S1 至 S6 重建（U8）", "STROBE v1 与补充表 S1 至 S6 重建（U8）为文档配套",
                          "U8 配套材料的未决项", "STROBE v1 与补充表 S1 至 S6（U8）：脚本", "（第③步 U8）", "447a64a2", "6e6bc37d"]))
chk("R-02", "AI record has U8 scope, row, gate note and responsibility",
    all(x in ait for x in ["U8 STROBE v1 与补充表 S1 至 S6 重建", "U8 更新后对 STROBE_checklist_en_v1_JAS.md", "2026-12-31 U8：", "447a64a2", "6e6bc37d"]))
chk("R-03", "U8 summary contains handbook marker and key numbers",
    "新版手册已读（2026-12-30）" in text(summ) and "447a64a2" in text(summ) and "6e6bc37d" in text(summ)
    and "108 项断言" in text(summ) and "97.1%" in text(summ))
chk("R-04", "records writing_check passed (no Chinese semicolon / dash)",
    "；" not in at and "；" not in ait and "——" not in at and "——" not in ait)

# progress files
pool = text(PIPE / "退稿处理任务池.md")
prog = text(PIPE / "退稿处理车道进度.md")
chk("P-01", "task pool has U8 entry starting with handbook-read marker",
    "  - 2026-12-31 03:25 新版手册已读（2026-12-30），已完成第③步 U8" in pool and "447a64a2" in pool and "6e6bc37d" in pool)
chk("P-02", "lane progress has U8 line starting with handbook-read marker",
    "- 2026-12-31 03:25 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in prog and "447a64a2" in prog and "6e6bc37d" in prog)
chk("P-03", "both progress files state R-07 remains unfinished and R-01 blocked",
    all("R-07 保持未完成" in x for x in [pool, prog]) and all("R-01" in x for x in [pool, prog]) and all("T-0163" in x for x in [pool, prog]))
chk("P-04", "previous U7 entries preserved",
    "2026-12-31 03:14 新版手册已读（2026-12-30），已完成第③步 U7" in pool
    and "2026-12-31 03:14 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in prog)

# A-lane files untouched
for fn in ["PROGRESS.md", "PENDING.md"]:
    p = PIPE / fn
    mt_ = datetime.datetime.fromtimestamp(p.stat().st_mtime)
    chk("A-" + fn, f"{fn} not modified this round (mtime before 03:15)", mt_.strftime("%H:%M") < "03:15", mt_.strftime("%Y-%m-%d %H:%M"))
chk("A-lock", "submission-locks.json not modified this round",
    datetime.datetime.fromtimestamp((ROOT / "_ops" / "submission-locks.json").stat().st_mtime).strftime("%H:%M") < "03:15")

passed = sum(1 for c in CHECKS if c["ok"])
failed = len(CHECKS) - passed
res = {"unit": "R-07 step 3 U8 independent verification", "generated_at": "2026-12-31",
       "manuscript_sha256": sha(ms), "assertions": {"total": len(CHECKS), "passed": passed, "failed": failed},
       "checks": CHECKS, "status": "PASS" if failed == 0 else "FAIL"}
RESULT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("VERIFY", res["status"], "total", len(CHECKS), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
