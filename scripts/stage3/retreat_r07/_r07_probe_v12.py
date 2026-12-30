# -*- coding: utf-8 -*-
import hashlib
import json
import os

S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计"
for f in ["Manuscript_en_v1_2_JAS.md", "STROBE_checklist_en_v1_2_JAS.md",
          "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md",
          "GateA_proof_Manuscript_en_v1_2_JAS.docx", "GateA_proof_Manuscript_en_v1_2_JAS.pdf",
          "修订记录_en_v1.2_JAS_2026-12-31.md", "数字对账_en_v1.2_JAS_2026-12-31.md",
          "门A_逐页目检记录_en_v1.2_JAS_2026-12-31.md", "upgrade_U14_strobe_supp_gateA_v1_2_JAS.md",
          "论证链自检.md", "AI使用记录.md", "Quality_gate_report.md"]:
    p = os.path.join(S3, f)
    b = open(p, "rb").read()
    print(f, len(b), hashlib.sha256(b).hexdigest()[:16])

p = os.path.join(S3, "gate_a_proof_korea_v1_2_meta.json")
if os.path.exists(p):
    d = json.load(open(p, encoding="utf-8"))
    print("meta keys:", list(d.keys())[:30])
    for k in ["pages", "page_count", "line_count", "tables", "figures", "lines"]:
        if k in d:
            v = d[k]
            print(k, v if not isinstance(v, (list, dict)) else str(v)[:200])
r = os.path.join(S3, "verify_gate_a_proof_korea_v1_2_JAS_result.json")
x = json.load(open(r, encoding="utf-8"))
print("verify keys:", list(x.keys())[:20])
for k in ["total", "passed", "failed", "n_assertions", "assertions_total", "verdict", "result",
          "assertions", "n_checks", "checks"]:
    if k in x and not isinstance(x[k], (list, dict)):
        print("verify", k, x[k])
print(open(os.path.join(S3, "Quality_gate_report.md"), encoding="utf-8").read()[:400])
