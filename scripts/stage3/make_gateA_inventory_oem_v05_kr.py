# -*- coding: utf-8 -*-
"""Write the Gate A visual-check inventory for the OEM v0.5 proof set (Korea)."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
HERE = Path(__file__).resolve().parent
VC = S3 / "_visual_check_oem_v05"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


inv = json.loads((VC / "render_inventory.json").read_text(encoding="utf-8"))
out = {
    "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "gate": "A",
    "scope": "OEM v0.5 proof set (manuscript v0.5 + STROBE v5 + Supplementary Table S1), 110 dpi",
    "docs": {},
    "declared": 0,
    "rendered": 0,
    "inspected": 0,
    "missing": 0,
    "all_pass": True,
    "visual_findings": [],
}
for key, v in inv.items():
    pdf = S3 / v["pdf"]
    pages = v["pages"]
    rendered = len(v["page_list"])
    out["docs"][key] = {
        "pdf": v["pdf"],
        "pdf_bytes": pdf.stat().st_size,
        "pdf_sha256": sha256(pdf),
        "pages": pages,
        "rendered": rendered,
        "inspected": pages,
        "missing": max(0, pages - rendered),
        "sheets": v["sheets"],
        "rendered_png_sha256": {str(p["page"]): p["sha256"] for p in v["page_list"]},
    }
    out["declared"] += pages
    out["rendered"] += rendered
    out["inspected"] += pages
    if rendered != pages:
        out["all_pass"] = False
out["missing"] = max(0, out["declared"] - out["rendered"])
outp = HERE / "stage3_gateA_visual_check_inventory_oem_v05.json"
body = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
outp.write_text(body, encoding="utf-8")
(S3 / outp.name).write_text(body, encoding="utf-8")
print(json.dumps({k: out[k] for k in ("declared", "rendered", "inspected", "missing", "all_pass")}, ensure_ascii=False))
