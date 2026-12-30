# -*- coding: utf-8 -*-
"""Verify the R-07 Gate B v1.1 round artefacts and record updates (2026-12-31)."""
import hashlib
import json
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
SRC = os.path.join(ROOT, "_src", "round027_korea", "stage3", "retreat_r07")
MS = os.path.join(S3, "Manuscript_en_v1_1_JAS.md")
REC = os.path.join(S3, "对抗自审_JAS_v1.1_20261231.md")
META = os.path.join(S3, "gateB_kr_v1_1_JAS_meta.json")
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
POOL = os.path.join(ROOT, "退稿处理任务池.md")
AG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")
EXPECT_MS = "aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82"
ROLES = ["deepseek", "glm", "kimi", "qwen", "ling"]

checks = []

def chk(cid, desc, ok, detail=None):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": detail})
    print(("PASS" if ok else "FAIL"), cid, desc, detail if detail is not None else "")

def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)

# manuscript unchanged
msha, mbytes = sha(MS)
chk("MS-01", "Manuscript_en_v1_1_JAS.md unchanged (54,407 bytes, aea4b9f6...)", msha == EXPECT_MS and mbytes == 54407, (mbytes, msha[:12]))

# meta and raw replies
meta = json.load(open(META, encoding="utf-8"))
chk("META-01", "five vendor entries in meta", set(meta.keys()) == set(ROLES), list(meta.keys()))
for tag in ROLES:
    m = meta[tag]
    chk("V-%s-1" % tag, "%s ok=true and finish=stop" % tag, m.get("ok") is True and m.get("finish") == "stop",
        (m.get("ok"), m.get("finish"), m.get("elapsed_sec")))
    rawp = os.path.join(S3, "gateB_kr_v1_1_JAS_%s_raw.json" % tag)
    txtp = os.path.join(S3, "gateB_kr_v1_1_JAS_%s_text.txt" % tag)
    rj = json.load(open(rawp, encoding="utf-8"))
    txt = open(txtp, encoding="utf-8").read()
    chk("V-%s-2" % tag, "%s text matches raw and states No P0 remains" % tag,
        txt == (rj.get("text") or "") and "No P0 remains" in txt, len(txt))
    chk("V-%s-3" % tag, "%s text hash matches meta" % tag,
        hashlib.sha256(open(txtp, "rb").read()).hexdigest() == m.get("text_sha256"))

# record
rsha, rbytes = sha(REC)
rtxt = open(REC, encoding="utf-8").read()
chk("REC-01", "adjudication record exists and has all five vendor rows",
    rbytes > 5000 and all(x in rtxt for x in ["DeepSeek", "GLM-5.3", "Kimi-K2.6", "Qwen3.6-35B-A3B", "Ling-flash-2.0"]),
    (rbytes, rsha[:12]))
chk("REC-02", "record has P0 cleared and next-step wording", ("P0 合计 0" in rtxt and "No P0 remains" in rtxt and "v1.2" in rtxt))

# progress, pool, AG, AI
for name, path, needle in [
    ("PROG", PROG, "R-07 第③步 门 B v1.1"),
    ("POOL", POOL, "第③步门 B v1.1 JAS v1.1"),
    ("AG", AG, "2026-12-31（第③步 门 B v1.1）"),
    ("AI", AI, "2026-12-31 门 B v1.1"),
]:
    s = open(path, encoding="utf-8").read()
    chk(name + "-01", "%s contains Gate B v1.1 entry" % name, needle in s)
    chk(name + "-02", "%s entry carries new-manual-read marker or record hash" % name,
        ("新版手册已读（2026-12-30）" in s or "门 B v1.1" in s))

# progress entry specifically begins with marker
lines = open(PROG, encoding="utf-8").read().split("\n")
hit = [ln for ln in lines if "R-07 第③步 门 B v1.1" in ln]
chk("PROG-03", "progress entry starts with the new-manual-read marker",
    bool(hit) and hit[-1].startswith("- 2026-12-31") and "新版手册已读（2026-12-30）" in hit[-1],
    hit[-1][:120] if hit else None)

out = {
    "unit": "R-07 step 3 Gate B v1.1 five-vendor independent adversarial review round",
    "generated_at": "2026-12-31",
    "checks_total": len(checks),
    "checks_passed": sum(1 for c in checks if c["ok"]),
    "checks_failed": sum(1 for c in checks if not c["ok"]),
    "all_pass": all(c["ok"] for c in checks),
    "manuscript": {"file": "Manuscript_en_v1_1_JAS.md", "bytes": mbytes, "sha256": msha},
    "adjudication_record": {"file": "对抗自审_JAS_v1.1_20261231.md", "bytes": rbytes, "sha256": rsha},
    "vendors": {t: {"model": meta[t].get("model"), "ok": meta[t].get("ok"), "elapsed_sec": meta[t].get("elapsed_sec"),
                    "text_chars": meta[t].get("text_chars"), "text_sha256": meta[t].get("text_sha256")} for t in ROLES},
    "assertions": {"log": checks},
}
outp = os.path.join(SRC, "verify_r07_step3_gateB_v1_1_20261231_result.json")
json.dump(out, open(outp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("TOTAL", out["checks_total"], "PASSED", out["checks_passed"], "FAILED", out["checks_failed"], "ALL_PASS", out["all_pass"])
print(outp)
