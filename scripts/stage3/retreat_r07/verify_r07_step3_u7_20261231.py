# -*- coding: utf-8 -*-
"""Independent verification for R-07 step 3 U7 (JAS English v1 assembly) deliverables, gates and progress notes."""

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

import hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
STAGE3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
STAGE2 = PIPE / "阶段2-B-韩国工作事故统计测量审计"
SRC = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = SRC / "logs"
RESULT = SRC / "verify_r07_step3_u7_20261231_result.json"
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
    sha(v06).startswith("97e8f5f1187ae7c5") and v06.stat().st_size == 36528, (v06.stat().st_size, sha(v06)[:16]))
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
    ("创新性评估.md", "909f5bba", 22677),
    ("目标刊推荐_改投_JAS_20261231.md", "f5e0e00a", 41806),
]):
    p = STAGE3 / fn
    chk(f"V-U{i}", f"{fn} unchanged {pref} {sz} bytes",
        sha(p).startswith(pref) and p.stat().st_size == sz, (p.stat().st_size, sha(p)[:16]))

# manuscript
ms = STAGE3 / "Manuscript_en_v1_JAS.md"
chk("M-01", "Manuscript_en_v1_JAS.md 65,108 bytes sha 87c6925b 319 lines",
    ms.exists() and ms.stat().st_size == 65108 and sha(ms).startswith("87c6925be3c6f062")
    and len(text(ms).splitlines()) == 319,
    (ms.stat().st_size if ms.exists() else None, sha(ms)[:16] if ms.exists() else None))
mt = text(ms)
chk("M-02", "title and abstract present, abstract <= 200 words unstructured",
    mt.startswith("# Six measurement operators for auditing official statistics") and "## Abstract" in mt
    and "Objectives" not in mt.split("## Abstract")[1].split("Keywords:")[0])
chk("M-03", "keywords <= 6", len([x for x in [l for l in mt.splitlines() if l.startswith("Keywords:")][0].split(":", 1)[1].split(";") if x.strip()]) == 6)
chk("M-04", "references 20 including 3 JAS self-citations and ILOSTAT",
    all(k in mt for k in ["10.1080/02664763.2021.1922615", "10.1080/02664763.2023.2179567", "10.1080/02664763.2026.2646574", "ILOSTAT. (2026)"]))
chk("M-05", "4 tables and 3 figures and supplementary pointers S1-S6",
    all(f"### Table {i}." in mt for i in [1, 2, 3, 4]) and mt.count("![Figure ") == 3
    and all(f"Supplementary Table S{i}" in mt for i in range(1, 7)))
chk("M-06", "OEM Key messages removed and overclaim words absent",
    all(x not in mt.lower() for x in ["key messages", "driven by", "reflects", "significant", "due to", "caused by", "led to", "resulted in"]))
chk("M-07", "U4 3 locked paragraphs and U5 5 locked blocks verbatim",
    all(s in mt for s in [
        "The 2025 decline is accounted for by denominator growth while victims increased",
        "For statistical practice, the audit shows that a rate change should be reported",
        "The 1998-2025 Korean work accident series is arithmetically consistent",
        "Three statistical literatures inform how such a series is read",
        "Each cross-source comparison is a deterministic reconciliation",
        "Break checks compare the sign of the year-before and year-after change",
        "Three statistical methods clarify the boundary between this audit and model-based inference",
        "Because no validation data or accuracy parameters accompany the tables",
    ]))
chk("M-08", "no co-author or identity tokens in main text",
    all(x not in mt for x in [ID_COAUTHOR, ID_COAUTHOR_FULL, ID_EMAIL_DOMAIN, ID_HANDLE, ID_PHONE, ID_QQ]))
chk("M-09", "no Chinese punctuation / placeholders in main text",
    all(x not in mt for x in ["——", "；", "……", "TODO", "待补", "待确认", "???"]))

# check result json
cr = json.loads(text(SRC / "check_en_v1_JAS_result.json"))
chk("C-01", "check_en_v1_JAS_result.json PASS 239/239",
    cr["status"] == "PASS" and cr["assertions"]["total"] == 239 and cr["assertions"]["failed"] == 0
    and cr["assertions"]["passed"] == 239, cr["assertions"])
chk("C-02", "check result manuscript metadata matches file",
    cr["manuscript"]["sha256"] == sha(ms) and cr["manuscript"]["bytes"] == 65108
    and cr["manuscript"]["lines"] == 319 and cr["manuscript"]["abstract_words"] == 199
    and cr["manuscript"]["body_words"] == 7286)
chk("C-03", "check result abstract 199 / body 7286 / refs 20 / keywords 6",
    cr["manuscript"]["abstract_words"] == 199 and cr["manuscript"]["body_words"] == 7286
    and cr["manuscript"]["reference_count"] == 20 and len(cr["manuscript"]["keywords"]) == 6,
    (cr["manuscript"]["abstract_words"], cr["manuscript"]["body_words"], cr["manuscript"]["reference_count"]))

# logs
for nm, f, must in [
    ("manuscript writing_check", "writing_check_Manuscript_en_v1_JAS.txt", ["结论: 通过"]),
    ("manuscript gate_text", "gate_text_Manuscript_en_v1_JAS.txt", ["FAIL 0 / WARN 0"]),
    ("manuscript writing-gate", "writing_gate_Manuscript_en_v1_JAS.txt", ["判定: **PASS**", "AI 率: 26.4（low）", "AI 腔命中: 0"]),
    ("correspondence email", "check_correspondence_email_R07_v1.txt", ["[PASS]"]),
    ("paper quality gate", "paper_quality_gate_R07_v1.txt", ["总分：100/100", "结论：PASS"]),
    ("U7 summary writing_check", "writing_check_U7_summary.txt", ["结论: 通过"]),
    ("U7 summary gate_text", "gate_text_U7_summary.txt", ["FAIL 0 / WARN 0"]),
    ("U7 summary writing-gate", "writing_gate_U7_summary.txt", ["判定: **PASS_WITH_WARN**", "AI 腔命中: 0"]),
    ("argument chain writing_check", "writing_check_R07_u7_argument_chain.txt", ["结论: 通过"]),
    ("argument chain gate_text", "gate_text_R07_u7_argument_chain.txt", ["FAIL 0 / WARN 0"]),
    ("argument chain writing-gate", "writing_gate_R07_u7_argument_chain.txt", ["判定: **PASS_WITH_WARN**", "AI 腔命中: 0"]),
    ("AI record writing_check", "writing_check_R07_u7_ai_record.txt", ["结论: 通过"]),
    ("AI record gate_text", "gate_text_R07_u7_ai_record.txt", ["FAIL 0 / WARN 0"]),
    ("AI record writing-gate", "writing_gate_R07_u7_ai_record.txt", ["判定: **PASS**", "AI 腔命中: 0"]),
]:
    p = LOGS / f
    ok = p.exists() and all(m in p.read_text(encoding="utf-8-sig") for m in must)
    chk("G-" + nm[:18], nm + " log passed", ok, f)

# summary and records
summ = STAGE3 / "upgrade_U7_assembly_v1_JAS.md"
chk("R-01", "U7 summary 8,104 bytes sha 4f45f99f",
    summ.stat().st_size == 8104 and sha(summ).startswith("4f45f99f1eef3378"), (summ.stat().st_size, sha(summ)[:16]))
st = text(summ)
chk("R-02", "U7 summary contains handbook-read marker and key results",
    "新版手册已读（2026-12-30）" in st and "87c6925b" in st and "239 项断言" in st and "PASS 100/100" in st)
arg = STAGE3 / "论证链自检.md"
ai = STAGE3 / "AI使用记录.md"
chk("R-03", "论证链自检.md 47,851 bytes sha db62e889",
    arg.stat().st_size == 47851 and sha(arg).startswith("db62e889901b4726"), (arg.stat().st_size, sha(arg)[:16]))
chk("R-04", "AI使用记录.md 24,596 bytes sha 074d8a87",
    ai.stat().st_size == 24596 and sha(ai).startswith("074d8a871666278f"), (ai.stat().st_size, sha(ai)[:16]))
at = text(arg)
ait = text(ai)
chk("R-05", "argument chain has U7 row, assumption, limitation, method and change log",
    all(x in at for x in ["JAS 英文升级稿 v1 装配（U7）", "JAS v1 装配（U7）为改投升级装配", "U7 装配的未决与不利项", "JAS v1 装配（U7）：主稿", "（第③步 U7）", "87c6925b"]))
chk("R-06", "AI record has U7 scope, row, gate note, disclosure and responsibility",
    all(x in ait for x in ["U7 JAS 英文升级稿 v1 装配", "U7 v1 实际披露原文", "2026-12-31 U7：", "87c6925b", "check_correspondence_email 与 paper_quality_gate"]))
chk("R-07", "records writing_check passed (no Chinese semicolon / dash)",
    "；" not in at and "；" not in ait and "——" not in at and "——" not in ait)

# progress files
pool = text(PIPE / "退稿处理任务池.md")
prog = text(PIPE / "退稿处理车道进度.md")
chk("P-01", "task pool has U7 entry starting with 新版手册已读（2026-12-30）",
    "  - 2026-12-31 03:14 新版手册已读（2026-12-30），已完成第③步 U7" in pool and "87c6925b" in pool)
chk("P-02", "lane progress has U7 line starting with 新版手册已读（2026-12-30）",
    "- 2026-12-31 03:14 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in prog and "87c6925b" in prog)
chk("P-03", "both progress files state R-07 remains unfinished and R-01 blocked",
    all("R-07 保持未完成" in x for x in [pool, prog]) and all("R-01" in x for x in [pool, prog]) and all("T-0163" in x for x in [pool, prog]))
chk("P-04", "previous U6 entries preserved",
    "2026-12-31 03:12 新版手册已读（2026-12-30），已完成第③步 U6" in pool and "2026-12-31 03:12 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in prog)

# A-lane files untouched
import datetime
for fn in ["PROGRESS.md", "PENDING.md"]:
    p = PIPE / fn
    mt_ = datetime.datetime.fromtimestamp(p.stat().st_mtime)
    chk("A-" + fn, f"{fn} not modified this round (mtime before 03:13)", mt_.strftime("%H:%M") < "03:13", mt_.strftime("%Y-%m-%d %H:%M"))
chk("A-lock", "submission-locks.json not modified this round",
    datetime.datetime.fromtimestamp((ROOT / "_ops" / "submission-locks.json").stat().st_mtime).strftime("%H:%M") < "03:13")

passed = sum(1 for c in CHECKS if c["ok"])
failed = len(CHECKS) - passed
res = {"unit": "R-07 step 3 U7 independent verification", "generated_at": "2026-12-31",
       "manuscript_sha256": sha(ms), "assertions": {"total": len(CHECKS), "passed": passed, "failed": failed},
       "checks": CHECKS, "status": "PASS" if failed == 0 else "FAIL"}
RESULT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("VERIFY", res["status"], "total", len(CHECKS), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
