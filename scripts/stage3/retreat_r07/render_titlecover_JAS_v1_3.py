# -*- coding: utf-8 -*-
"""Render the JAS v1.3 Title Page and Cover Letter check PDFs at 110 dpi into 2-page spreads."""
import sys
from pathlib import Path
from PIL import Image
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
OUT = HERE / "titlecover_pages_jas_v1_3"
SPREAD = OUT / "spreads"
SPREAD.mkdir(parents=True, exist_ok=True)
for stem in ("Title_Page_JAS_v1.3_check", "Cover_Letter_JAS_v1.3_check"):
    pdf = HERE / f"{stem}.pdf"
    d = pymupdf.open(str(pdf))
    files = []
    for i, pg in enumerate(d, 1):
        pix = pg.get_pixmap(dpi=110)
        p = OUT / f"{stem}_page_{i:02d}.png"
        pix.save(str(p))
        files.append(p)
        print(stem, i, round(pg.rect.width, 1), round(pg.rect.height, 1), pix.width, pix.height)
    d.close()
    for k in range(0, len(files), 2):
        imgs = [Image.open(f).convert("RGB") for f in files[k:k + 2]]
        h = max(im.height for im in imgs)
        w = sum(im.width for im in imgs) + 20 * (len(imgs) - 1)
        canvas = Image.new("RGB", (w, h), "white")
        x = 0
        for im in imgs:
            canvas.paste(im, (x, 0))
            x += im.width + 20
        sp = SPREAD / f"{stem}_spread_{k + 1:02d}_{min(k + 2, len(files)):02d}.png"
        canvas.save(str(sp))
        print("spread", sp.name, canvas.size)
