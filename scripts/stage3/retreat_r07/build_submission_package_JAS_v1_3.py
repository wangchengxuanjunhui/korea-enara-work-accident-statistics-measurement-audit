# -*- coding: utf-8 -*-
"""Assemble the JAS v1.3 submission package (R-07, rejection-handling lane, U21).

Inputs (read-only, SHA-256 checked before and after):
  论文流水线/阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_3_JAS.md
  论文流水线/阶段3-B-韩国工作事故统计测量审计/STROBE_checklist_en_v1_3_JAS.md
  论文流水线/阶段3-B-韩国工作事故统计测量审计/Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md
  论文流水线/阶段3-B-韩国工作事故统计测量审计/Title_Page_JAS_v1.3_2026-12-31.docx
  论文流水线/阶段3-B-韩国工作事故统计测量审计/Cover_Letter_JAS_v1.3_2026-12-31.docx
  论文流水线/阶段3-B-韩国工作事故统计测量审计/figures/Figure1..3 (Korea, 600 dpi .tif + .png)

Outputs:
  论文流水线/阶段3-B-韩国工作事故统计测量审计/投稿包_JAS_v1.3/
      Manuscript_en_v1_3_JAS.docx
      Title_Page_JAS_v1.3_2026-12-31.docx
      Cover_Letter_JAS_v1.3_2026-12-31.docx
      Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx
      STROBE_checklist_en_v1_3_JAS.docx
      Figures/Figure1..3.tif (+ .png backups)
      UPLOAD_MANIFEST.json
  _src/round027_korea/stage3/retreat_r07/pkg_JAS_v1_3_pdf/*.pdf (Word-rendered verification copies)
  _src/round027_korea/stage3/retreat_r07/build_submission_package_JAS_v1_3_meta.json
"""
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
JOSE_DIR = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round010_wrkenv")
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(JOSE_DIR))
import build_gate_a_proof_korea_v1_3_JAS as K  # noqa: E402
import build_gate_a_proof_jose_v3_1 as H  # noqa: E402
from docx import Document  # noqa: E402
from docx.enum.section import WD_ORIENT  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Cm, Pt  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402

PKG = S3 / "投稿包_JAS_v1.3"
PDF_DIR = HERE / "pkg_JAS_v1_3_pdf"
META = HERE / "build_submission_package_JAS_v1_3_meta.json"

MS_MD = S3 / "Manuscript_en_v1_3_JAS.md"
STROBE_MD = S3 / "STROBE_checklist_en_v1_3_JAS.md"
SUP_MD = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md"
TP_DOCX = S3 / "Title_Page_JAS_v1.3_2026-12-31.docx"
CL_DOCX = S3 / "Cover_Letter_JAS_v1.3_2026-12-31.docx"
PROOF_DOCX = S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx"
FIG_DIR = S3 / "figures"

FIGS = [
    ("Figure1_Korea_annual_series_breaks", FIG_DIR / "Figure1_Korea_annual_series_breaks.tif",
     FIG_DIR / "Figure1_Korea_annual_series_breaks.png"),
    ("Figure2_Korea_rate_decline_denominator_closure", FIG_DIR / "Figure2_Korea_rate_decline_denominator_closure.tif",
     FIG_DIR / "Figure2_Korea_rate_decline_denominator_closure.png"),
    ("Figure3_Korea_external_products_rule_steps", FIG_DIR / "Figure3_Korea_external_products_rule_steps.tif",
     FIG_DIR / "Figure3_Korea_external_products_rule_steps.png"),
]

OUT_MS = PKG / "Manuscript_en_v1_3_JAS.docx"
OUT_TP = PKG / "Title_Page_JAS_v1.3_2026-12-31.docx"
OUT_CL = PKG / "Cover_Letter_JAS_v1.3_2026-12-31.docx"
OUT_SUP = PKG / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx"
OUT_STROBE = PKG / "STROBE_checklist_en_v1_3_JAS.docx"
OUT_MANIFEST = PKG / "UPLOAD_MANIFEST.json"

MS_SHA = "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c"
MS_BYTES = 54934
STROBE_SHA = "89669989aab31d5552a74664aee46675d6f4ace39b59aeadce7f9bc6a6d436cc"
STROBE_BYTES = 15530
SUP_SHA = "ffc33f37ea135e9c75e1fed7fb6f87161f0dd3346925322a5a715ff1677ab95b"
SUP_BYTES = 27989
TP_SHA = "605ba74872aaf7bbed2ef53362996b8cff3f6865bc941e62823df3d1872fcc48"
TP_BYTES = 37983
CL_SHA = "3db722381698cf1c306d09d1e74284351fd265be1382d6362d5f03b09afc4b51"
CL_BYTES = 40017
PROOF_SHA = "f297849301aabbe73d2febb0910d94e34906e48a69ec470719dbf52c11183037"
FIG_SHA = {
    "Figure1.tif": "06c5b3ad57816e203f67efbab0f0967ba76f7377ea5901bed169d8a8dd8f2c1a",
    "Figure1.png": "73fd0312b3fdac6fe7bc13c9ad1622bf8f2943f589a620ac24de9f8fe7e9e4b5",
    "Figure2.tif": "cf4a7e56b8d26500bd292dce1a46609d0a573b85908cd3de45669c6e90f49d62",
    "Figure2.png": "4919b7a15b195d6160a123b12ee4502afad6a429effc680c8d66a5d7da97a35a",
    "Figure3.tif": "a38449ae347bb0d7e0cc717eba173f929e67c35f389c5dcaa1c21c85f4cc2ca2",
    "Figure3.png": "e07815a8dec0b511982c98eb39c3dbd12078daa14ff6396198402dcb652a4e4d",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_blocks_generic(lines):
    blocks = []
    i, n = 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("> "):
            blocks.append(("note", s[2:].strip()))
            i += 1
            continue
        if s.startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip())
                i += 1
            blocks.append(("table", tbl))
            continue
        if s.startswith("#### "):
            blocks.append(("h3", s[5:].strip())); i += 1; continue
        if s.startswith("### "):
            blocks.append(("h2", s[4:].strip())); i += 1; continue
        if s.startswith("## "):
            blocks.append(("h1", s[3:].strip())); i += 1; continue
        if s.startswith("# "):
            blocks.append(("title", s[2:].strip())); i += 1; continue
        if s.startswith("- "):
            blocks.append(("bullet", s[2:].strip())); i += 1; continue
        if re.match(r"^\d+\.\s", s):
            blocks.append(("numitem", s)); i += 1; continue
        para_lines = [s]
        i += 1
        while i < n:
            ns = lines[i].strip()
            if (not ns or ns == "---" or ns.startswith("|") or ns.startswith("#")
                    or ns.startswith("- ") or ns.startswith("> ")
                    or re.match(r"^\d+\.\s", ns)):
                break
            para_lines.append(ns)
            i += 1
        blocks.append(("p", " ".join(para_lines)))
    return blocks


def normalize_table(tbl):
    ncol = len(H.split_row(tbl[0]))
    out = []
    for idx, ln in enumerate(tbl):
        cells = H.split_row(ln)
        if idx == 1 and all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            cells = cells[:ncol] + ["---"] * max(0, ncol - len(cells))
        else:
            cells = cells[:ncol] + [""] * max(0, ncol - len(cells))
        out.append("| " + " | ".join(cells) + " |")
    return out


def table_pt_for(ncol):
    if ncol <= 3:
        return 8.5
    if ncol == 4:
        return 8.0
    if ncol == 5:
        return 7.8
    if ncol == 6:
        return 7.6
    if ncol == 7:
        return 7.2
    if ncol <= 10:
        return 6.8
    if ncol <= 13:
        return 6.2
    return 5.6


def build_supp_doc(src_md: Path, out_docx: Path, title: str, subject: str):
    lines = src_md.read_text(encoding="utf-8").splitlines()
    blocks = parse_blocks_generic(lines)
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width = Cm(29.7)
    sec.page_height = Cm(21.0)
    sec.top_margin = sec.bottom_margin = Cm(2.0)
    sec.left_margin = sec.right_margin = Cm(2.2)
    sec.header_distance = Cm(1.0)
    sec.footer_distance = Cm(1.0)
    H.add_page_number_footer(sec)
    style = doc.styles["Normal"]
    style.font.name = H.FONT
    style.font.size = Pt(10)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), H.FONT)

    counts = {}
    n_tables = 0
    for kind, val in blocks:
        counts[kind] = counts.get(kind, 0) + 1
        if kind == "title":
            H.paragraph(doc, val, size=15, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=0, after=10, line=1.15, keep_next=True)
        elif kind == "h1":
            H.paragraph(doc, val, size=12.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=10, after=4, line=1.15, keep_next=True)
        elif kind == "h2":
            H.paragraph(doc, val, size=11, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=8, after=3, line=1.15, keep_next=True)
        elif kind == "h3":
            H.paragraph(doc, val, size=10, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=6, after=2, line=1.15, keep_next=True)
        elif kind == "note":
            H.paragraph(doc, val, size=9, before=0, after=4, line=1.15,
                        align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
        elif kind == "bullet":
            H.paragraph(doc, val, size=9, before=0, after=1, line=1.15,
                        align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.5, hanging=0.3)
        elif kind == "numitem":
            H.paragraph(doc, val, size=9, before=0, after=1, line=1.15,
                        align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.5, hanging=0.5)
        elif kind == "table":
            tbl = normalize_table(val)
            ncol = len(H.split_row(tbl[0]))
            t = H.add_table(doc, tbl, table_pt=table_pt_for(ncol), total_cm=25.3)
            if len(t.rows) <= 10:
                for ri, row in enumerate(t.rows):
                    keep = ri < len(t.rows) - 1
                    for cell in row.cells:
                        for p in cell.paragraphs:
                            p.paragraph_format.keep_with_next = keep
            H.paragraph(doc, "", size=3, before=0, after=0, line=1.0)
            n_tables += 1
        elif kind == "p":
            H.paragraph(doc, val, size=9.5, before=0, after=3, line=1.15,
                        align=WD_ALIGN_PARAGRAPH.LEFT)
        else:
            raise ValueError(f"unexpected block type {kind}")

    doc.core_properties.title = title
    doc.core_properties.author = ""
    doc.core_properties.last_modified_by = ""
    doc.core_properties.subject = subject
    doc.core_properties.comments = ""
    doc.core_properties.keywords = ""
    doc.core_properties.category = ""
    doc.save(str(out_docx))
    return {"counts": counts, "tables": n_tables, "blocks": len(blocks)}


def docx_text(path: Path) -> str:
    d = Document(str(path))
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                parts.append(c.text)
    return "\n".join(parts)


def main():
    for p in (MS_MD, STROBE_MD, SUP_MD, TP_DOCX, CL_DOCX, PROOF_DOCX):
        assert p.exists(), p
    for _, tif, png in FIGS:
        assert tif.exists() and png.exists(), (tif, png)

    src_before = {
        "ms": sha256(MS_MD), "strobe": sha256(STROBE_MD), "sup": sha256(SUP_MD),
        "tp": sha256(TP_DOCX), "cl": sha256(CL_DOCX), "proof": sha256(PROOF_DOCX),
    }
    assert src_before["ms"] == MS_SHA and MS_MD.stat().st_size == MS_BYTES
    assert src_before["strobe"] == STROBE_SHA and STROBE_MD.stat().st_size == STROBE_BYTES
    assert src_before["sup"] == SUP_SHA and SUP_MD.stat().st_size == SUP_BYTES
    assert src_before["tp"] == TP_SHA and TP_DOCX.stat().st_size == TP_BYTES
    assert src_before["cl"] == CL_SHA and CL_DOCX.stat().st_size == CL_BYTES
    assert src_before["proof"] == PROOF_SHA
    for i, (key, tif, png) in enumerate(FIGS, 1):
        assert sha256(tif) == FIG_SHA[f"Figure{i}.tif"], tif
        assert sha256(png) == FIG_SHA[f"Figure{i}.png"], png

    if PKG.exists():
        shutil.rmtree(PKG)
    (PKG / "Figures").mkdir(parents=True)
    PDF_DIR.mkdir(parents=True, exist_ok=True)

    # 1) Main manuscript DOCX built with the same verified layout as the Gate A v1.3 proof
    K.SRC = MS_MD
    K.FIGURES = [png for _, _, png in FIGS]
    K.OUT_DOCX = OUT_MS
    counts = K.build()
    d = Document(str(OUT_MS))
    d.core_properties.title = "Manuscript - Journal of Applied Statistics Research Article v1.3 (anonymized)"
    d.core_properties.author = ""
    d.core_properties.last_modified_by = ""
    d.core_properties.subject = "Journal of Applied Statistics submission"
    d.core_properties.comments = ""
    d.core_properties.keywords = ""
    d.core_properties.category = ""
    d.save(str(OUT_MS))
    ms_text = docx_text(OUT_MS)
    proof_text = docx_text(PROOF_DOCX)
    assert ms_text == proof_text, "rebuilt manuscript text differs from Gate A proof"
    ms_pdf = PDF_DIR / "Manuscript_en_v1_3_JAS.pdf"
    ms_pdf_info = H.convert_to_pdf(OUT_MS, ms_pdf)

    # 2) Supplementary Tables S1-S6 DOCX (landscape)
    sup_info = build_supp_doc(
        SUP_MD, OUT_SUP,
        "Supplementary Tables S1 to S6 - South Korea work accident statistics measurement audit, 1998-2025 (JAS v1.3)",
        "Journal of Applied Statistics submission")
    sup_pdf = PDF_DIR / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.pdf"
    sup_pdf_info = H.convert_to_pdf(OUT_SUP, sup_pdf)

    # 3) STROBE checklist DOCX (landscape)
    strobe_info = build_supp_doc(
        STROBE_MD, OUT_STROBE,
        "STROBE checklist - Manuscript_en_v1_3_JAS (JAS submission)",
        "Journal of Applied Statistics submission")
    strobe_pdf = PDF_DIR / "STROBE_checklist_en_v1_3_JAS.pdf"
    strobe_pdf_info = H.convert_to_pdf(OUT_STROBE, strobe_pdf)

    # 4) Title page and cover letter copied byte-identically from verified DOCX files
    shutil.copy2(TP_DOCX, OUT_TP)
    shutil.copy2(CL_DOCX, OUT_CL)

    # 5) Figures: 600 dpi TIFF plus PNG backups
    for i, (n, tif, png) in enumerate(FIGS, 1):
        shutil.copy2(tif, PKG / "Figures" / f"Figure{i}.tif")
        shutil.copy2(png, PKG / "Figures" / f"Figure{i}.png")

    # 6) Manifest
    items = [
        {"order": 1, "item": "Cover Letter", "file": "Cover_Letter_JAS_v1.3_2026-12-31.docx",
         "type": "DOCX", "anonymized": False},
        {"order": 2, "item": "Title Page", "file": "Title_Page_JAS_v1.3_2026-12-31.docx",
         "type": "DOCX", "anonymized": False},
        {"order": 3, "item": "Manuscript (anonymized, 31 pages with continuous line numbers)",
         "file": "Manuscript_en_v1_3_JAS.docx", "type": "DOCX", "anonymized": True},
        {"order": 4, "item": "Supplementary Tables S1-S6",
         "file": "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx", "type": "DOCX", "anonymized": True},
        {"order": 5, "item": "STROBE checklist (34 sub-items, 33 reported, 1 not applicable)",
         "file": "STROBE_checklist_en_v1_3_JAS.docx", "type": "DOCX", "anonymized": True},
    ]
    for i in range(1, 4):
        items.append({"order": 5 + i, "item": f"Figure {i}", "file": f"Figures/Figure{i}.tif",
                      "type": "TIFF 600 dpi RGB", "anonymized": True})
    for it in items:
        fp = PKG / it["file"]
        it["sha256"] = sha256(fp)
        it["bytes"] = fp.stat().st_size

    manifest = {
        "journal": "Journal of Applied Statistics (JAS)",
        "publisher": "Taylor & Francis / Routledge",
        "issn": "0266-4763",
        "eissn": "1360-0532",
        "article_type": "Research Article",
        "review_model": "single-anonymized (anonymized main manuscript; author details on separate Title Page)",
        "submission_system": "Taylor & Francis submission portal (journal home page https://www.tandfonline.com/journals/cjas20 returned HTTP 403 to scripted probe on 2026-12-31; portal entry to be opened through the browser channel in the submission round)",
        "manuscript_version": "v1.3",
        "date": "2026-12-31",
        "source_manuscript": "Manuscript_en_v1_3_JAS.md",
        "source_manuscript_sha256": MS_SHA,
        "upload_items": items,
        "figure_backups_png": [f"Figures/Figure{i}.png" for i in range(1, 4)],
        "notes": [
            "Manuscript DOCX rebuilt from Manuscript_en_v1_3_JAS.md (319 lines, 54,934 bytes, SHA-256 6640bd32...) with the verified Gate A v1.3 layout: A4, Times New Roman 12 pt, double spacing, 4 tables (216 non-empty cells), 3 figures, continuous line numbers 2-617, footer Page X of Y, 31 pages; text identical to GateA_proof_Manuscript_en_v1_3_JAS.docx.",
            "Supplementary Tables S1-S6 DOCX built from Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md (330 lines, 27,989 bytes, SHA-256 ffc33f37...); 18 markdown table blocks, landscape.",
            "STROBE checklist DOCX built from STROBE_checklist_en_v1_3_JAS.md (44 lines, 15,530 bytes, SHA-256 89669989...); 34 sub-items, Reported 33, N/A 1 (6b), applicable coverage 33/33 = 100.0 percent, all sub-items 33/34 = 97.1 percent.",
            "Figures are 600 dpi RGB TIFF (4016x6240 for Figure 1, 4016x5520 for Figures 2 and 3); PNG backups in Figures/ are not separate upload items.",
            "Anonymized DOCX files carry empty core-property author fields; Title Page and Cover Letter carry author details by design.",
        ],
    }
    OUT_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    src_after = {
        "ms": sha256(MS_MD), "strobe": sha256(STROBE_MD), "sup": sha256(SUP_MD),
        "tp": sha256(TP_DOCX), "cl": sha256(CL_DOCX), "proof": sha256(PROOF_DOCX),
    }
    assert src_before == src_after, "source changed during build"

    meta = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "package_dir": str(PKG),
        "manifest": str(OUT_MANIFEST),
        "manifest_sha256": sha256(OUT_MANIFEST),
        "manifest_bytes": OUT_MANIFEST.stat().st_size,
        "sources": {
            "Manuscript_en_v1_3_JAS.md": {"bytes": MS_MD.stat().st_size, "sha256": src_before["ms"]},
            "STROBE_checklist_en_v1_3_JAS.md": {"bytes": STROBE_MD.stat().st_size, "sha256": src_before["strobe"]},
            "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md": {"bytes": SUP_MD.stat().st_size, "sha256": src_before["sup"]},
            "Title_Page_JAS_v1.3_2026-12-31.docx": {"bytes": TP_DOCX.stat().st_size, "sha256": src_before["tp"]},
            "Cover_Letter_JAS_v1.3_2026-12-31.docx": {"bytes": CL_DOCX.stat().st_size, "sha256": src_before["cl"]},
            "GateA_proof_Manuscript_en_v1_3_JAS.docx": {"bytes": PROOF_DOCX.stat().st_size, "sha256": src_before["proof"]},
            "figures": {tif.name: {"bytes": tif.stat().st_size, "sha256": sha256(tif)}
                        for _, tif, _ in FIGS} | {png.name: {"bytes": png.stat().st_size, "sha256": sha256(png)}
                                                  for _, _, png in FIGS},
        },
        "docs": {
            "manuscript": {"path": str(OUT_MS), "bytes": OUT_MS.stat().st_size, "sha256": sha256(OUT_MS),
                           "pages": ms_pdf_info["pages"], "words": ms_pdf_info["words"],
                           "counts": counts, "pdf_pages": ms_pdf_info["pages"],
                           "text_equals_gateA_proof": True},
            "supplementary_tables": {"path": str(OUT_SUP), "bytes": OUT_SUP.stat().st_size,
                                     "sha256": sha256(OUT_SUP), "pages": sup_pdf_info["pages"],
                                     "words": sup_pdf_info["words"],
                                     "table_blocks": sup_info["tables"], "blocks": sup_info["blocks"]},
            "strobe_checklist": {"path": str(OUT_STROBE), "bytes": OUT_STROBE.stat().st_size,
                                 "sha256": sha256(OUT_STROBE), "pages": strobe_pdf_info["pages"],
                                 "words": strobe_pdf_info["words"],
                                 "table_blocks": strobe_info["tables"], "blocks": strobe_info["blocks"]},
            "title_page": {"path": str(OUT_TP), "bytes": OUT_TP.stat().st_size, "sha256": sha256(OUT_TP)},
            "cover_letter": {"path": str(OUT_CL), "bytes": OUT_CL.stat().st_size, "sha256": sha256(OUT_CL)},
        },
        "pdfs": {"manuscript": str(ms_pdf), "supplementary_tables": str(sup_pdf),
                 "strobe_checklist": str(strobe_pdf)},
        "upload_items": items,
        "source_hashes_unchanged": True,
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: meta[k] for k in ("generated", "package_dir", "manifest_sha256",
                                            "manifest_bytes", "docs", "upload_items")},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
