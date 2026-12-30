# -*- coding: utf-8 -*-
"""Verify the R-07 Gate B v1.2 re-review round artifacts and record updates."""
import hashlib
import json
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
R07 = os.path.join(ROOT, "_src", "round027_korea", "stage3", "retreat_r07")
checks = []


def chk(name, cond, detail=None):
    checks.append({"id": name, "ok": bool(cond), "detail": str(detail)[:300] if detail is not None else None})


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


ms = os.path.join(S3, "Manuscript_en_v1_2_JAS.md")
ms_sha, ms_bytes = sha(ms)
chk("MS-HASH", ms_sha == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6", ms_sha)
chk("MS-BYTES", ms_bytes == 54620, ms_bytes)
for f, pre in [("Manuscript_en_v1_1_JAS.md", "aea4b9f6"), ("Manuscript_en_v1_JAS.md", "40fafacb"),
               ("Manuscript_draft_v0.6.md", "97e8f5f1")]:
    h, _ = sha(os.path.join(S3, f))
    chk("PRIOR-" + f, h.startswith(pre), h[:12])

rec = os.path.join(S3, "对抗自审_JAS_v1.2_20261231.md")
rec_sha, rec_bytes = sha(rec)
chk("REC-HASH", rec_sha == "bc87cb0727885a579cf31e2dcf8ab91e04c548ba3a37ccedf405e078d4a09e91", rec_sha)
chk("REC-BYTES", rec_bytes == 14309, rec_bytes)
rt = open(rec, encoding="utf-8").read()
for token in ["新版手册已读（2026-12-30）", "No P0 remains", "P1-1", "P1-2", "ByteDance-Seed/Seed-OSS-36B-Instruct",
              "0.0891", "0.0939", "门 B v1.2 复评 P0 清零", "R-07 保持未完成"]:
    chk("REC-TOKEN-" + token[:20], token in rt)

meta = json.load(open(os.path.join(S3, "gateB_kr_v1_2_JAS_meta.json"), encoding="utf-8"))
chk("META-3-VENDORS", sorted(meta.keys()) == ["deepseek", "glm", "seed"], sorted(meta.keys()))
for tag in ["deepseek", "glm", "seed"]:
    m = meta[tag]
    chk("META-" + tag + "-OK", m["ok"] is True and m["finish"] == "stop", (m["ok"], m["finish"]))
    chk("META-" + tag + "-PROMPT", os.path.exists(os.path.join(S3, m["prompt_file"])), m["prompt_file"])
    txt = open(os.path.join(S3, m["text_file"]), encoding="utf-8").read()
    chk("TEXT-" + tag + "-NOP0", "No P0 remains" in txt, len(txt))
    chk("TEXT-" + tag + "-CHARS", len(txt) == m["text_chars"], (len(txt), m["text_chars"]))
chk("META-NEW-VENDOR", "ByteDance-Seed/Seed-OSS-36B-Instruct" == meta["seed"]["model"], meta["seed"]["model"])

prog = open(os.path.join(ROOT, "退稿处理车道进度.md"), encoding="utf-8").read()
chk("PROG-ENTRY", "- 2026-12-31 04:34 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in prog)
chk("PROG-GATE-B-V12", "第③步 门 B v1.2 复评" in prog)
chk("PROG-ENDS-NEWLINE", prog.endswith("\n"))
pool = open(os.path.join(ROOT, "退稿处理任务池.md"), encoding="utf-8").read()
chk("POOL-ENTRY", "2026-12-31 04:34 新版手册已读（2026-12-30），已完成第③步门 B v1.2 复评" in pool)
ag = open(os.path.join(S3, "论证链自检.md"), encoding="utf-8").read()
ai = open(os.path.join(S3, "AI使用记录.md"), encoding="utf-8").read()
chk("AG-ENTRY", "2026-12-31（第③步 门 B v1.2 复评）" in ag)
chk("AI-ENTRY", "2026-12-31 门 B v1.2 复评" in ai)

passed = sum(1 for c in checks if c["ok"])
failed = [c for c in checks if not c["ok"]]
out = {"total": len(checks), "passed": passed, "failed": len(failed), "checks": checks}
res = os.path.join(R07, "verify_r07_step3_gateB_v1_2_20261231_result.json")
json.dump(out, open(res, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("TOTAL", len(checks), "PASSED", passed, "FAILED", len(failed))
for c in failed:
    print("FAIL", c["id"], c["detail"])
print("result", res, hashlib.sha256(open(res, "rb").read()).hexdigest()[:16])
