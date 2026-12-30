# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 U16 (v1.3 STROBE + supplementary tables S1-S6 rebuild, 2026-12-31)."""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
S3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
R07 = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
OUT = R07 / "verify_r07_step3_u16_20261231_result.json"
LOGS = R07 / "logs"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read(p):
    return Path(p).read_text(encoding="utf-8")


MS = S3 / "Manuscript_en_v1_3_JAS.md"
MS12 = S3 / "Manuscript_en_v1_2_JAS.md"
STROBE = S3 / "STROBE_checklist_en_v1_3_JAS.md"
SUPP = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md"
SUMMARY = S3 / "upgrade_U16_strobe_supp_v1_3_JAS.md"
BUILD_RES = R07 / "build_u16_strobe_supp_v1_3_result.json"
BUILD_SCRIPT = R07 / "build_u16_strobe_supp_v1_3_JAS.py"

chk("M-01", "v1.3 manuscript unchanged 319 lines 54,934 bytes sha 6640bd32",
    MS.stat().st_size == 54934 and len(read(MS).splitlines()) == 319
    and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
chk("M-02", "v1.2 manuscript unchanged 54,620 bytes sha 1daebc32",
    MS12.stat().st_size == 54620
    and sha(MS12) == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6")

bres = json.loads(read(BUILD_RES))
chk("B-01", "build result PASS 115/115 failed 0",
    bres["status"] == "PASS" and bres["assertions"] == {"total": 115, "passed": 115, "failed": 0},
    bres["assertions"])
chk("B-02", "build result manuscript entry 319 lines 54,934 bytes sha 6640bd32",
    bres["manuscript"]["lines"] == 319 and bres["manuscript"]["bytes"] == 54934
    and bres["manuscript"]["sha256"] == sha(MS), bres["manuscript"])
chk("B-03", "build script exists and V13 assertions present in result",
    BUILD_SCRIPT.exists() and len([c for c in bres["checks"] if c["id"].startswith("V13-")]) >= 7,
    len([c for c in bres["checks"] if c["id"].startswith("V13-")]))

chk("S-01", "STROBE v1.3 exists 15,530 bytes sha 89669989",
    STROBE.stat().st_size == 15530
    and sha(STROBE) == "89669989aab31d5552a74664aee46675d6f4ace39b59aeadce7f9bc6a6d436cc")
st = read(STROBE)
chk("S-02", "STROBE v1.3 has 34 rows 33 Reported 1 N/A and v1.3 pointer",
    st.count("| Reported |") == 33 and st.count("| Not applicable |") == 1
    and "Manuscript_en_v1_3_JAS.md" in st and "Manuscript_en_v1_2_JAS.md" not in st
    and "33/33 (100%)" in st and "33/34 (97.1%)" in st)
chk("S-03", "STROBE v1.3 keeps 182 abstract words and current SHA-256",
    "182 words" in st and "199 words" not in st
    and "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c" in st
    and "1daebc3226123a03" not in st)
import re
nums = [int(x) for x in re.findall(r"lines? (\d+)", st)]
chk("S-04", "STROBE v1.3 line anchors all within 1..319",
    len(nums) >= 30 and all(1 <= n <= 319 for n in nums), (len(nums), min(nums), max(nums)))

chk("P-01", "Supplementary v1.3 exists 27,989 bytes sha ffc33f37",
    SUPP.stat().st_size == 27989
    and sha(SUPP) == "ffc33f37ea135e9c75e1fed7fb6f87161f0dd3346925322a5a715ff1677ab95b")
su = read(SUPP)
chk("P-02", "Supplementary v1.3 header points to v1.3 and no v1.2 pointer remains",
    "`Manuscript_en_v1_3_JAS.md` (319 lines, 54,934 bytes, SHA-256 6640bd32" in su
    and "Manuscript_en_v1_2_JAS.md" not in su)
chk("P-03", "Supplementary v1.3 keeps all six tables and key values",
    all(x in su for x in ["## Supplementary Table S1.", "## Supplementary Table S2.",
                          "## Supplementary Table S3.", "## Supplementary Table S4.",
                          "## Supplementary Table S5.", "## Supplementary Table S6.",
                          "22,597,776", "22,754,436", "156,660", "1.0069325", "0.6885%"])
    and all(f"| {y} |" in su for y in range(1998, 2026)))

chk("D-01", "U16 summary exists 3,053 bytes sha 32c67a70",
    SUMMARY.stat().st_size == 3053 and sha(SUMMARY).startswith("32c67a700c4064ca"))
sm = read(SUMMARY)
chk("D-02", "summary carries 新版手册已读 and U16 facts",
    "新版手册已读（2026-12-30）" in sm and "115 项断言 0 失败" in sm
    and "89669989" in sm and "ffc33f37" in sm and "182 words" in sm)

AG = read(S3 / "论证链自检.md")
AI = read(S3 / "AI使用记录.md")
chk("R-01", "论证链自检 U16 note appended with 新版手册已读 and no full-width semicolon",
    "第③步 U16" in AG and "新版手册已读（2026-12-30）" in AG
    and "build_u16_strobe_supp_v1_3_JAS.py" in AG and "；" not in AG)
chk("R-02", "AI使用记录 U16 note appended",
    "2026-12-31 U16" in AI and "build_u16_strobe_supp_v1_3_JAS.py" in AI)

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
chk("E-01", "lane progress has U16 entry starting with 新版手册已读（2026-12-30）",
    "- 2026-12-31 04:49 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in PROG
    and "第③步 U16" in PROG)
chk("E-02", "task pool has U16 sub-bullet under R-07",
    "  - 2026-12-31 04:49 新版手册已读（2026-12-30），已完成第③步 U16" in POOL
    and "build_u16_strobe_supp_v1_3_JAS.py" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if l.startswith("  - 2026-12-31 04:49 "))
chk("E-03", "U16 sub-bullet follows U15 sub-bullet and R-07 stays open",
    lines[idx - 1].startswith("  - 2026-12-31 04:46 ") and any(l.startswith("- [ ] R-07") for l in lines))

chk("G-01", "U16 gate logs exist for STROBE, supplementary, summary, argument chain and AI record",
    all((LOGS / f"U16_{tool}_{tag}.txt").exists() for tag in ["STROBE_v1_3", "Supp_v1_3", "summary", "argument_chain", "AI_record"]
        for tool in ["writing_check", "gate_text", "writing_gate"]))
wc_s = read(LOGS / "U16_gate_text_STROBE_v1_3.txt")
wc_p = read(LOGS / "U16_gate_text_Supp_v1_3.txt")
wc_m = read(LOGS / "U16_gate_text_summary.txt")
chk("G-02", "gate_text reports FAIL 0 / WARN 0 on all three new docs",
    all("FAIL 0 / WARN 0" in x for x in [wc_s, wc_p, wc_m]))
chk("G-03", "paper quality gate PASS 100/100 and correspondence gate PASS",
    "100/100" in read(LOGS / "U16_paper_quality_gate.txt")
    and "PASS" in read(LOGS / "U16_paper_quality_gate.txt")
    and (LOGS / "U16_check_correspondence_email.txt").exists())

chk("U-01", "v1.1, v1 and v0.6 manuscripts unchanged",
    (S3 / "Manuscript_en_v1_1_JAS.md").stat().st_size == 54407
    and sha(S3 / "Manuscript_en_v1_1_JAS.md").startswith("aea4b9f6dc2a56d5")
    and (S3 / "Manuscript_en_v1_JAS.md").stat().st_size == 65033
    and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0e6ae")
    and (S3 / "Manuscript_draft_v0.6.md").stat().st_size == 36528
    and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187ae7c5"))
chk("U-02", "STROBE v1.2, Supplementary v1.2 and Gate A v1.2 proof unchanged",
    (S3 / "STROBE_checklist_en_v1_2_JAS.md").stat().st_size == 15530
    and sha(S3 / "STROBE_checklist_en_v1_2_JAS.md").startswith("c0f4d0c9d96ac37d")
    and (S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md").stat().st_size == 27989
    and sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md").startswith("415ead9ae746e955")
    and (S3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx").stat().st_size == 1693210
    and (S3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf").stat().st_size == 818879)

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 step 3 U16 v1.3 STROBE and supplementary tables rebuild independent verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "strobe": {"file": STROBE.name, "bytes": STROBE.stat().st_size, "sha256": sha(STROBE)},
        "supplementary": {"file": SUPP.name, "bytes": SUPP.stat().st_size, "sha256": sha(SUPP)},
        "u16_summary": {"file": SUMMARY.name, "bytes": SUMMARY.stat().st_size, "sha256": sha(SUMMARY)},
        "argument_chain": {"file": "论证链自检.md", "bytes": (S3 / "论证链自检.md").stat().st_size, "sha256": sha(S3 / "论证链自检.md")},
        "ai_record": {"file": "AI使用记录.md", "bytes": (S3 / "AI使用记录.md").stat().st_size, "sha256": sha(S3 / "AI使用记录.md")},
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("status", out["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
