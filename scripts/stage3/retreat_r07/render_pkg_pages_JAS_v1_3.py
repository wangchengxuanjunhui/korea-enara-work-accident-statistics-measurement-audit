# -*- coding: utf-8 -*-
"""Render all pages of the JAS v1.3 package STROBE and Supplementary PDFs to plates."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
import pymupdf
from PIL import Image

HERE = Path(__file__).resolve().parent
PDF_DIR = HERE / "pkg_JAS_v1_3_pdf"
OUT = HERE / "pkg_JAS_v1_3_pages"
OUT.mkdir(exist_ok=True)

PLAN = {
    "STROBE_checklist_en_v1_3_JAS.pdf": [[1, 2, 3]],
    "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.pdf": [[1, 2, 3, 4], [5, 6, 7, 8], [9]],
}


def plate(pdf_path: Path, pages, dst: Path, dpi=110):
    doc = pymupdf.open(str(pdf_path))
    imgs = []
    for pno in pages:
        pg = doc[pno - 1]
        pix = pg.get_pixmap(dpi=dpi)
        imgs.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
    doc.close()
    w = max(im.width for im in imgs)
    h = max(im.height for im in imgs)
    cols, rows = 2, (len(imgs) + 1) // 2
    canvas = Image.new("RGB", (cols * w + 20, rows * h + 10 * (rows + 1)), "white")
    for i, im in enumerate(imgs):
        r, c = divmod(i, cols)
        canvas.paste(im, (10 + c * (w + 10), 10 + r * (h + 10)))
    canvas.save(dst)


def main():
    for fn, groups in PLAN.items():
        stem = Path(fn).stem
        for gi, pages in enumerate(groups, 1):
            dst = OUT / f"{stem}_plate{gi}_{'_'.join(f'p{p:03d}' for p in pages)}.png"
            plate(PDF_DIR / fn, pages, dst)
            print(dst.name, dst.stat().st_size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
