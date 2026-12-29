# -*- coding: utf-8 -*-
"""Render all v0.5 OEM proof PDF pages to PNG at 110 dpi and build 2x2 contact
sheets for Gate A visual inspection (round-027 Korea candidate 2)."""
import hashlib
import json
import sys
from pathlib import Path

import pymupdf
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
HERE = Path(__file__).resolve().parent
OUT = S3 / "_visual_check_oem_v05"
OUT.mkdir(exist_ok=True)

PDFS = {
    "manuscript": "Manuscript_v0.5_OEM_门A校样.pdf",
    "strobe": "STROBE_v5_OEM_门A校样.pdf",
    "table_s1": "Table_S1_OEM_门A校样.pdf",
}

inventory = {}
for key, name in PDFS.items():
    d = pymupdf.open(str(S3 / name))
    pages = []
    imgs = []
    for i, pg in enumerate(d):
        pix = pg.get_pixmap(dpi=110)
        png = OUT / f"{key}_p{i + 1:02d}.png"
        pix.save(str(png))
        pages.append({"page": i + 1, "png": png.name, "bytes": png.stat().st_size,
                      "sha256": hashlib.sha256(png.read_bytes()).hexdigest(),
                      "width": pix.width, "height": pix.height})
        imgs.append(Image.open(png).convert("RGB"))
    d.close()
    sheets = []
    for s in range(0, len(imgs), 4):
        chunk = imgs[s:s + 4]
        w = max(im.width for im in chunk)
        h = max(im.height for im in chunk)
        sheet = Image.new("RGB", (w * 2 + 30, h * 2 + 30), "white")
        for k, im in enumerate(chunk):
            x = (k % 2) * (w + 15) + 15
            y = (k // 2) * (h + 15) + 15
            sheet.paste(im, (x, y))
        sp = OUT / f"{key}_sheet{s // 4 + 1:02d}.png"
        sheet.save(sp)
        sheets.append({"sheet": sp.name, "pages": [s + 1 + k for k in range(len(chunk))],
                       "bytes": sp.stat().st_size})
    inventory[key] = {"pdf": name, "pages": len(pages), "page_list": pages, "sheets": sheets}

(OUT / "render_inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: {"pages": v["pages"], "sheets": len(v["sheets"])} for k, v in inventory.items()}, ensure_ascii=False))
print("total pages", sum(v["pages"] for v in inventory.values()))
