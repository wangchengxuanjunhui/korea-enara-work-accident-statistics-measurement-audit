# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 v1.3 revision round (2026-12-31).

Checks the v1.3 manuscript, build and check results, revision record, new-rule
files, task pool and lane progress entries, document gates, and that v1.2, v1.1,
v1 and v0.6 manuscripts and the v1.2 companion files are unchanged.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
S3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
R07 = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = R07 / "logs"
OUT = R07 / "verify_r07_step3_v1_3_20261231_result.json"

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
MS11 = S3 / "Manuscript_en_v1_1_JAS.md"
REC = S3 / "修订记录_en_v1.3_JAS_2026-12-31.md"
BUILD_META = R07 / "build_en_v1_3_JAS_meta.json"
CHECK_RES = R07 / "check_en_v1_3_JAS_result.json"

t = read(MS)
raw = MS.read_bytes()

# manuscript facts
chk("M-01", "v1.3 manuscript 54,934 bytes, 319 lines, sha 6640bd32",
    len(raw) == 54934 and len(t.splitlines()) == 319
    and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c",
    (len(raw), len(t.splitlines()), sha(MS)[:16]))
m_ab = re.search(r"^## Abstract\n(.*?)^Keywords:", t, re.S | re.M)
ab = " ".join(m_ab.group(1).split())
chk("M-02", "abstract 182 words and 156,660 once", len(ab.split()) == 182 and ab.count("156,660") == 1, len(ab.split()))
body = t[t.index("## 1. Introduction"):t.index("## Declarations")]
t2c = t[:t.index("## Declarations")]
chk("M-03", "body 5,562 words and title to Conclusions 5,775 words",
    len(body.split()) == 5562 and len(t2c.split()) == 5775, (len(body.split()), len(t2c.split())))
chk("M-04", "v1.3 keywords, 4 tables, 3 figures and 20 references retained",
    "Keywords: measurement audit; rounding intervals; reporting breaks; official statistics; data quality; occupational injuries" in t
    and all(f"### Table {i}." in t for i in [1, 2, 3, 4])
    and t.count("![Figure ") == 3
    and len([x for x in t[t.index("## References"):t.index("## Tables")].strip().split("\n\n") if x.strip()][1:]) == 20)

# build and check results
bm = json.loads(read(BUILD_META))
cm = json.loads(read(CHECK_RES))
chk("R-01", "build meta PASS 29/29 and source v1.2 hash 1daebc32",
    bm["status"] == "PASS" and bm["assertions"] == {"total": 29, "passed": 29, "failed": 0}
    and bm["source"]["sha256"].startswith("1daebc3226123a03")
    and bm["output"]["sha256"] == sha(MS))
chk("R-02", "check_en v1.3 PASS 337/337", cm["status"] == "PASS" and cm["assertions"]["failed"] == 0
    and cm["assertions"]["total"] == 337, cm["assertions"])
chk("R-03", "v1.2 source unchanged 54,620 bytes and sha 1daebc32",
    MS12.stat().st_size == 54620 and sha(MS12).startswith("1daebc3226123a03"))
chk("R-04", "v1.1, v1 and v0.6 manuscripts unchanged",
    MS11.stat().st_size == 54407 and sha(MS11).startswith("aea4b9f6dc2a56d5")
    and (S3 / "Manuscript_en_v1_JAS.md").stat().st_size == 65033 and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0e6ae")
    and (S3 / "Manuscript_draft_v0.6.md").stat().st_size == 36528 and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187ae7c5"))

# revision record
rt = read(REC)
chk("D-01", "revision record starts with 新版手册已读 and lists P1-1 and accepted P2 items",
    "新版手册已读（2026-12-30）" in rt and all(x in rt for x in [
        "P1-1", "rounded to two decimals", "0.0939", "R5 flags", "0.04 ten further cells",
        "2025 annual report footnote", "accounts for", "1.47", "2.647", "under-300 levels",
        "R1 to R4", "R5 to R9", "from unrounded components"]))
chk("D-02", "revision record states P1-2 not accepted and next steps",
    "P1-2" in rt and "不采纳" in rt and "数字对账" in rt and "门 A v1.3" in rt)
chk("D-03", "record sha 0d61e896", sha(REC).startswith("0d61e89654e3b2cd5b5ee5aba34a627a79b5133dc0252febea4dfbfa64480433"))

# new-rule files and logs
AG = read(S3 / "论证链自检.md")
AI = read(S3 / "AI使用记录.md")
chk("N-01", "论证链自检 v1.3 note appended and 新版手册已读",
    "2026-12-31（第③步 v1.3 修订）" in AG and "Manuscript_en_v1_3_JAS.md" in AG and "新版手册已读（2026-12-30）" in AG)
chk("N-02", "AI使用记录 v1.3 note appended",
    "2026-12-31 v1.3 修订" in AI and "check_en_v1_3_JAS.py" in AI)

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
chk("P-01", "lane progress has v1.3 entry starting with 新版手册已读（2026-12-30）",
    "- 2026-12-31 04:38 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in PROG
    and "第③步 v1.3 修订" in PROG)
chk("P-02", "task pool has v1.3 sub-bullet under R-07",
    "  - 2026-12-31 04:38 新版手册已读（2026-12-30），已完成第③步 v1.3 修订" in POOL
    and "Manuscript_en_v1_3_JAS.md" in POOL)
plines = POOL.split("\n")
idx = next(i for i, l in enumerate(plines) if "2026-12-31 04:38 新版手册已读" in l)
chk("P-03", "v1.3 sub-bullet follows the Gate B v1.2 sub-bullet and R-07 stays open",
    "2026-12-31 04:34" in plines[idx - 1] and any(l.startswith("- [ ] R-07") for l in plines))

# document gates
def logtext(name):
    return (LOGS / name).read_text(encoding="utf-8", errors="replace")

chk("G-01", "manuscript writing-gate PASS (AI rate 25.6 low) and gate_text FAIL 0 / WARN 0",
    "判定: **PASS**" in logtext("v13_writing_gate_ms.txt")
    and "AI 率: 25.6" in logtext("v13_writing_gate_ms.txt")
    and "FAIL 0 / WARN 0" in logtext("v13_gate_text_ms.txt"))
chk("G-02", "revision record writing-gate PASS and gate_text FAIL 0 / WARN 0",
    "判定: **PASS**" in logtext("v13_writing_gate_record.txt")
    and "FAIL 0 / WARN 0" in logtext("v13_gate_text_record.txt"))
chk("G-03", "argument chain and AI record writing-gate non-blocking",
    "PASS" in logtext("v13_writing_gate_论证链自检.txt") and "FAIL" not in logtext("v13_writing_gate_论证链自检.txt")
    and "判定: **PASS**" in logtext("v13_writing_gate_AI使用记录.txt"))
for script, tag in [(ROOT / "_ops/scripts/check_correspondence_email.py", "check_correspondence_email"),
                    (ROOT / "_ops/scripts/paper_quality_gate.py", "paper_quality_gate")]:
    r = subprocess.run([sys.executable, str(script), str(S3)], capture_output=True)
    chk("G-04-" + tag, tag + " exit 0", r.returncode == 0, r.returncode)

# unmodified companion v1.2 files
chk("U-01", "STROBE v1.2 and Supplementary v1.2 unchanged",
    (S3 / "STROBE_checklist_en_v1_2_JAS.md").stat().st_size == 15530
    and (S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md").stat().st_size == 27989)
chk("U-02", "Gate A v1.2 proof files unchanged",
    (S3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx").stat().st_size == 1693210
    and (S3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf").stat().st_size == 818879)
chk("U-03", "STROBE v1.1, Supplementary v1.1 and Gate A v1.1 unchanged",
    (S3 / "STROBE_checklist_en_v1_1_JAS.md").stat().st_size == 15530
    and (S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md").stat().st_size == 27989
    and (S3 / "GateA_proof_Manuscript_en_v1_1_JAS.docx").stat().st_size == 1693064
    and (S3 / "GateA_proof_Manuscript_en_v1_1_JAS.pdf").stat().st_size == 818368)

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
res = {
    "unit": "R-07 step 3 v1.3 revision independent verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "lines": len(t.splitlines()), "sha256": sha(MS)},
        "record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
        "argument_chain": {"file": "论证链自检.md", "bytes": (S3 / "论证链自检.md").stat().st_size, "sha256": sha(S3 / "论证链自检.md")},
        "ai_record": {"file": "AI使用记录.md", "bytes": (S3 / "AI使用记录.md").stat().st_size, "sha256": sha(S3 / "AI使用记录.md")},
        "build_meta": {"file": BUILD_META.name, "status": bm["status"], "assertions": bm["assertions"]},
        "check_result": {"file": CHECK_RES.name, "status": cm["status"], "assertions": cm["assertions"]},
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("status", res["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
