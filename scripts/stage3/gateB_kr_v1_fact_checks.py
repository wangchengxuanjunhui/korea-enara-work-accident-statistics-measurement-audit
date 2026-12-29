# -*- coding: utf-8 -*-
"""Machine fact checks for the Gate B v1 record and v0.3 revision (Korea audit)."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
SRC = BASE / "_src" / "round027_korea" / "stage3"
checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def txt(p):
    return p.read_text(encoding="utf-8")


chk("H_v02", "v0.2 hash unchanged", sha(S3 / "Manuscript_draft_v0.2.md") == "a9de58d595acd4cd9df61e62d15ce34ebb09b6e17d75c36769a6ab424efea6b8")
chk("H_v03", "v0.3 hash matches record", sha(S3 / "Manuscript_draft_v0.3.md") == "357a29347e56e509d005bc185dd49d2bd1e1c432b2080388d312abc8feef65e3")
chk("H_st2", "STROBE v2 unchanged", sha(S3 / "STROBE_checklist_en_v2_Korea.md") == "716a8781e37f7d9e09582859fefe7841561e4986bbd8cb27988320183d345260")
chk("H_st3", "STROBE v3 hash matches record", sha(S3 / "STROBE_checklist_en_v3_Korea.md") == "33840159c5c8856fc49eb1aa07b4d0335da670d1fb6c41d0dbeaf55a9ba9982a" and (S3 / "STROBE_checklist_en_v3_Korea.md").stat().st_size == 12045)

meta = json.loads((S3 / "gateB_kr_v1_meta.json").read_text(encoding="utf-8"))
chk("V1_all_ok", "all five v1 vendors ok stop", all(meta[k]["ok"] and meta[k]["finish_reason"] == "stop" for k in ("deepseek", "kimi", "glm", "ling", "qwen")))
chk("V1_models", "v1 models as recorded", meta["glm"]["model"] == "zai-org/GLM-5.3" and meta["deepseek"]["model"] == "deepseek-v4-pro" and meta["kimi"]["model"] == "Pro/moonshotai/Kimi-K2.6")
v1texts = {k: txt(S3 / f"gateB_kr_v1_{k}_text.txt") for k in ("deepseek", "kimi", "glm", "ling", "qwen")}
chk("V1_p0_none", "four vendors say P0 none / P0_REMAINS no", all(("P0: none" in v1texts[k] or "P0: none" in v1texts[k].replace("**", "")) for k in ("deepseek", "kimi", "ling", "qwen")))
chk("V1_glm_p0", "GLM raised P0_REMAINS yes with superlative issue", "P0_REMAINS: yes" in v1texts["glm"] and "largest single-year" in v1texts["glm"])
chk("V1_ling_mislabel", "Ling has explicit P0: none at end", "P0: none" in v1texts["ling"] and "P0_REMAINS: no" in v1texts["ling"])

v3 = txt(S3 / "Manuscript_draft_v0.3.md")
for t in ["12.50% single-year rise", "2002 accident fatality rate is on the revised basis", "printed 1.30 per 10,000",
          "19,073,438", "18,560,142", "0.4841%", "0.5364%", "+10.80%", "-2.69%", "0.6511%", "-2.32%",
          "-4.10%", "-12.02%", "coal mining and quarrying", "138.29%", "4.61%", "1,520", "7,411",
          "DeepSeek Harness", "Supplementary Table S1", "Treat the printed cell as a hard break",
          "pre-specified as 0.2 percentage points", "the 2002 and 2003 reports came from",
          "within the databases searched we identified no study"]:
    chk("V3_T_" + t, f"v0.3 contains {t}", t in v3)
for t in ["largest single-year", "second-largest", "within rounding error", "2003 and 2004 reports",
          "conventional tolerance", "we found no study", "property of the total column",
          "Holm Ingelsrud", "Lilley", "linkage studies"]:
    chk("V3_A_" + t, f"v0.3 removed {t}", t not in v3)
refs_block = re.search(r"## References\n(.*?)\n## Tables", v3, re.S).group(1)
ref_nums = [int(x) for x in re.findall(r"^(\d+)\.", refs_block, re.M)]
chk("V3_refs", "16 references 1-16, 3 OEM self-cites, 3 removed absent", ref_nums == list(range(1, 17)) and all(d in refs_block for d in ["10.1136/oemed-2023-109318", "10.1136/oemed-2020-107257", "10.1136/oemed-2021-107856"]) and not any(d in refs_block for d in ["oemed-2022-108773", "oemed-2020-106687", "oemed-2020-106812"]))

rec = json.loads((S3 / "stage3_v03_numbers_reconciliation.json").read_text(encoding="utf-8"))
chk("REC", "v0.3 reconciliation 238 checks 0 failed", rec["checks_total"] == 238 and rec["failed"] == 0 and rec["passed"] == 238, (rec["checks_total"], rec["passed"], rec["failed"]))
gates = json.loads((SRC / "stage3_v03_doc_gates_kr.json").read_text(encoding="utf-8"))
chk("GATES", "v0.3 document gates all_pass true", gates.get("all_pass") is True)
qgr = txt(S3 / "Quality_gate_report.md")
chk("PQG", "paper_quality_gate PASS 100/100", "总分：100/100" in qgr and "结论：PASS" in qgr)

npass = sum(1 for c in checks if c["ok"])
res = {"checks_total": len(checks), "passed": npass, "failed": len(checks) - npass,
       "all_pass": npass == len(checks), "checks": checks}
(S3 / "gateB_kr_v1_fact_checks_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print("checks", len(checks), "passed", npass, "failed", len(checks) - npass)
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
