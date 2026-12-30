# -*- coding: utf-8 -*-
"""Build the Korea JAS v1.1 Gate A proof DOCX/PDF from Manuscript_en_v1_1_JAS.md (R-07, U12).

Source is read-only and SHA-256 checked before and after. Layout: A4, 2.54 cm
margins, Times New Roman 12 pt, double spacing for body, references and notes,
single-spaced three-line tables, continuous line numbers in the left margin,
footer Page X of Y, three figures embedded in the Figure legends section (one
per page with its caption). No word, number, punctuation or table cell of the
source Markdown is changed.
"""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import win32com.client as win32
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
HERE = Path(__file__).resolve().parent
SRC = STAGE3 / "Manuscript_en_v1_1_JAS.md"
FIG_DIR = STAGE3 / "figures"
FIGURES = [
    FIG_DIR / "Figure1_Korea_annual_series_breaks.png",
    FIG_DIR / "Figure2_Korea_rate_decline_denominator_closure.png",
    FIG_DIR / "Figure3_Korea_external_products_rule_steps.png",
]
OUT_DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_1_JAS.docx"
OUT_PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_1_JAS.pdf"
META_JSON = HERE / "gate_a_proof_korea_v1_1_meta.json"

FONT = "Times New Roman"
BODY_PT = 12
NOTE_PT = 10
CAPTION_PT = 9.5
TITLE_PT = 14
LINE_BODY = 2.0
LINE_TABLE = 1.0
FIG_WIDTH_CM = 14.0


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_run_font(run, size=BODY_PT, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for key in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(key), FONT)


def add_rich_text(par, text, size=BODY_PT, base_bold=False, base_italic=False):
    """Add text honouring **bold** and *italic* markers."""
    pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            seg = text[pos:m.start()]
            if seg:
                r = par.add_run(seg)
                set_run_font(r, size=size, bold=base_bold, italic=base_italic)
        tok = m.group(0)
        if tok.startswith("**"):
            r = par.add_run(tok[2:-2])
            set_run_font(r, size=size, bold=True, italic=base_italic)
        else:
            r = par.add_run(tok[1:-1])
            set_run_font(r, size=size, bold=base_bold, italic=True)
        pos = m.end()
    if pos < len(text):
        seg = text[pos:]
        if seg:
            r = par.add_run(seg)
            set_run_font(r, size=size, bold=base_bold, italic=base_italic)
    return par


def paragraph(doc, text, size=BODY_PT, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT,
              before=0, after=4, line=LINE_BODY, left_indent=None, hanging=None,
              keep_next=False, keep_together=False):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    pf.keep_with_next = keep_next
    pf.keep_together = keep_together
    if text:
        add_rich_text(p, text, size=size, base_bold=bold, base_italic=italic)
    return p


def add_line_numbers(section):
    sectPr = section._sectPr
    for el in sectPr.findall(qn("w:lnNumType")):
        sectPr.remove(el)
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:start"), "1")
    ln.set(qn("w:restart"), "continuous")
    ln.set(qn("w:distance"), "360")
    cols = sectPr.find(qn("w:cols"))
    if cols is not None:
        cols.addprevious(ln)
    else:
        sectPr.append(ln)


def add_page_number_footer(section, size=9):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r0 = p.add_run("Page ")
    set_run_font(r0, size=size)
    for instr in ("PAGE", "NUMPAGES"):
        if instr == "NUMPAGES":
            rmid = p.add_run(" of ")
            set_run_font(rmid, size=size)
        f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "
        f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
        r = p.add_run(); set_run_font(r, size=size)
        r._r.append(f1); r._r.append(it); r._r.append(f2)


def set_cell_border(cell, edge, sz):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    el = tcBorders.find(qn("w:" + edge))
    if el is None:
        el = OxmlElement("w:" + edge)
        tcBorders.append(el)
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(sz))
    el.set(qn("w:space"), "0")
    el.set(qn("w:color"), "000000")


def clear_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = tblPr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tblPr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = borders.find(qn("w:" + edge))
        if el is None:
            el = OxmlElement("w:" + edge)
            borders.append(el)
        el.set(qn("w:val"), "none")
        el.set(qn("w:sz"), "0")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "auto")


def set_table_width_percent(table, pct=5000):
    tblPr = table._tbl.tblPr
    for el in tblPr.findall(qn("w:tblW")):
        tblPr.remove(el)
    w = OxmlElement("w:tblW")
    w.set(qn("w:w"), str(pct))
    w.set(qn("w:type"), "pct")
    tblPr.append(w)
    for el in tblPr.findall(qn("w:tblLayout")):
        tblPr.remove(el)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def set_row_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def set_cell_margins(table, top=20, bottom=20, left=20, right=20):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement("w:" + k)
        el.set(qn("w:w"), str(v))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)


def parse_alignment(sep_line):
    cells = [c.strip() for c in sep_line.strip().strip("|").split("|")]
    out = []
    for c in cells:
        if c.startswith(":") and c.endswith(":"):
            out.append(WD_ALIGN_PARAGRAPH.CENTER)
        elif c.endswith(":"):
            out.append(WD_ALIGN_PARAGRAPH.RIGHT)
        else:
            out.append(WD_ALIGN_PARAGRAPH.LEFT)
    return out


def strip_plain(txt):
    return txt.replace("**", "").replace("*", "")


def add_table(doc, raw_lines, tno):
    rows_raw = []
    for ln in raw_lines:
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            s = s[1:-1]
        rows_raw.append([c.strip() for c in s.split("|")])
    header = rows_raw[0]
    aligns = parse_alignment(raw_lines[1])
    body = rows_raw[2:]
    ncol = len(header)
    for r in body:
        if len(r) != ncol:
            raise ValueError(f"table {tno}: column mismatch ({len(r)} != {ncol}): {r}")
    all_rows = [header] + body
    usable_cm = 21.0 - 2 * 2.54
    cell_margin_twips = 20
    margins_cm = cell_margin_twips / 1440 * 2.54 * 2

    def longest_token(txt):
        toks = re.split(r"[\s/]+", strip_plain(txt))
        return max((len(t) for t in toks if t), default=1)

    table_pt = None
    widths = None
    for pt in (9.0, 8.5, 8.0, 7.5, 7.0, 6.5, 6.0, 5.5):
        char_cm = 0.021 * pt
        mins = [max(longest_token(r[j]) for r in all_rows) * char_cm + margins_cm
                for j in range(ncol)]
        mins = [max(0.55, m) for m in mins]
        if sum(mins) <= usable_cm:
            table_pt = pt
            maxlens = [max(len(strip_plain(row[j])) for row in all_rows) for j in range(ncol)]
            weights = [max(1, ml) for ml in maxlens]
            leftover = usable_cm - sum(mins)
            extra = [leftover * w / sum(weights) for w in weights]
            widths = [mins[j] + extra[j] for j in range(ncol)]
            break
    if widths is None:
        raise ValueError(f"table {tno}: cannot fit column minimum widths")
    table = doc.add_table(rows=1 + len(body), cols=ncol)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    clear_table_borders(table)
    set_table_width_percent(table, 5000)
    set_cell_margins(table, top=20, bottom=20, left=cell_margin_twips, right=cell_margin_twips)
    tblGrid = table._tbl.tblGrid
    gridCols = tblGrid.findall(qn("w:gridCol"))
    for j, gc in enumerate(gridCols):
        gc.set(qn("w:w"), str(int(widths[j] / 2.54 * 1440)))
    hdr = table.rows[0]
    set_row_header(hdr)
    set_row_cant_split(hdr)
    for j, txt in enumerate(header):
        cell = hdr.cells[j]
        cell.width = Cm(widths[j])
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = LINE_TABLE
        p.paragraph_format.keep_with_next = True
        add_rich_text(p, txt, size=table_pt, base_bold=True)
        set_cell_border(cell, "top", 12)
        set_cell_border(cell, "bottom", 6)
    for i, row_vals in enumerate(body, start=1):
        row = table.rows[i]
        set_row_cant_split(row)
        for j, txt in enumerate(row_vals):
            cell = row.cells[j]
            cell.width = Cm(widths[j])
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = aligns[j] if j < len(aligns) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = LINE_TABLE
            p.paragraph_format.keep_with_next = True
            add_rich_text(p, txt, size=table_pt)
            if i == len(body):
                set_cell_border(cell, "bottom", 12)
    return table, table_pt


def parse_blocks(lines):
    blocks = []
    i, n = 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip())
                i += 1
            blocks.append(("table", tbl))
            continue
        if s.startswith("!["):
            blocks.append(("figure", s))
            i += 1
            continue
        if s.startswith("### "):
            blocks.append(("h2", s[4:].strip())); i += 1; continue
        if s.startswith("## "):
            blocks.append(("h1", s[3:].strip())); i += 1; continue
        if s.startswith("# "):
            blocks.append(("title", s[2:].strip())); i += 1; continue
        para_lines = [s]
        i += 1
        while i < n:
            ns = lines[i].strip()
            if not ns or ns.startswith("|") or ns.startswith("#") or ns.startswith("!["):
                break
            para_lines.append(ns)
            i += 1
        blocks.append(("p", " ".join(para_lines)))
    return blocks


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(2.54)
    sec.right_margin = Cm(2.54)
    add_line_numbers(sec)
    add_page_number_footer(sec)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(BODY_PT)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    return doc


def add_figure(doc, fno, title, body, first=False):
    img = FIGURES[fno - 1]
    if not img.exists():
        raise FileNotFoundError(img)
    p_img = doc.add_paragraph()
    if not first:
        p_img.paragraph_format.page_break_before = True
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(2)
    p_img.paragraph_format.space_after = Pt(6)
    p_img.paragraph_format.line_spacing = 1.0
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(str(img), width=Cm(FIG_WIDTH_CM))
    p = paragraph(doc, "", size=CAPTION_PT, before=0, after=10, line=1.15, keep_together=True)
    add_rich_text(p, title + " " + body, size=CAPTION_PT)
    return p


def build():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    blocks = parse_blocks(lines)
    marked = []
    for i, (k, v) in enumerate(blocks):
        if k == "p" and i + 1 < len(blocks) and blocks[i + 1][0] == "table":
            marked.append(("table_title", v))
        else:
            marked.append((k, v))
    blocks = marked
    doc = new_doc()

    in_refs = False
    in_decl = False
    table_idx = 0
    fig_idx = 0
    table_fonts = {}
    heading_seq = []
    pending_fig_caption = None
    section_pages_marker = {}

    for idx, (kind, val) in enumerate(blocks):
        if kind == "title":
            paragraph(doc, val, size=TITLE_PT, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
                      before=0, after=8, line=1.5, keep_next=True)
            continue
        if kind == "h1":
            heading = val.strip()
            heading_seq.append(heading)
            in_refs = heading.lower() == "references"
            in_decl = heading.lower() == "declarations"
            hp = paragraph(doc, heading, size=BODY_PT, bold=True, before=10, after=4, line=LINE_BODY,
                           keep_next=True)
            if heading in ("Tables", "Figure legends", "Supplementary material"):
                hp.paragraph_format.page_break_before = True
            continue
        if kind == "h2":
            heading = val.strip()
            if heading.startswith("Table "):
                hp = paragraph(doc, heading, size=BODY_PT, bold=True, before=8, after=2, line=LINE_BODY,
                               keep_next=True)
                if heading.startswith("Table 2."):
                    hp.paragraph_format.page_break_before = True
            else:
                hp = paragraph(doc, heading, size=BODY_PT, bold=True, before=10, after=4, line=LINE_BODY,
                               keep_next=True)
            continue
        if kind == "table":
            table_idx += 1
            _, tpt = add_table(doc, val, table_idx)
            table_fonts[f"Table {table_idx}"] = tpt
            sp = doc.add_paragraph()
            sp.paragraph_format.space_before = Pt(0)
            sp.paragraph_format.space_after = Pt(0)
            sp.paragraph_format.line_spacing = 1.0
            sp.paragraph_format.keep_with_next = True
            r = sp.add_run("")
            set_run_font(r, size=4)
            continue
        if kind == "table_title":
            tp = paragraph(doc, val, size=BODY_PT, bold=True, before=8, after=2, line=LINE_BODY,
                           keep_next=True)
            if val.startswith("Table 2."):
                tp.paragraph_format.page_break_before = True
            continue
        if kind == "figure":
            if pending_fig_caption is None:
                raise ValueError("figure image without a preceding legend")
            fig_idx += 1
            title, body = pending_fig_caption
            add_figure(doc, fig_idx, title, body, first=(fig_idx == 1))
            pending_fig_caption = None
            continue
        if kind == "p":
            txt = val
            if txt.startswith("Note:"):
                paragraph(doc, txt, size=NOTE_PT, before=2, after=8, line=1.5, keep_together=True)
                continue
            if in_refs:
                paragraph(doc, txt, size=BODY_PT, before=0, after=4, line=LINE_BODY,
                          left_indent=0.75, hanging=0.75, keep_together=True)
                continue
            if re.match(r"^\*\*Figure \d+\.\*\*", txt):
                m = re.match(r"^(\*\*Figure \d+\.\*\*)\s*(.*)$", txt, re.S)
                pending_fig_caption = (m.group(1), m.group(2))
                continue
            if in_decl and txt.startswith("**"):
                paragraph(doc, txt, size=BODY_PT, before=2, after=4, line=LINE_BODY)
                continue
            paragraph(doc, txt, size=BODY_PT, before=0, after=4, line=LINE_BODY)
            continue
        raise ValueError("unknown block kind: " + kind)

    if table_idx != 4:
        raise ValueError(f"expected 4 table objects, got {table_idx}")
    if fig_idx != 3:
        raise ValueError(f"expected 3 figures, got {fig_idx}")
    if pending_fig_caption is not None:
        raise ValueError("unmatched figure caption")
    if heading_seq[:1] != ["Abstract"] or "References" not in heading_seq or "Tables" not in heading_seq:
        raise ValueError("unexpected heading sequence: " + repr(heading_seq))

    cp = doc.core_properties
    cp.title = "GateA proof Manuscript_en_v1_1_JAS (R-07)"
    cp.author = ""
    cp.last_modified_by = ""
    cp.comments = ""
    cp.keywords = ""
    cp.subject = "Journal of Applied Statistics manuscript v1.1 Gate A proof"
    doc.save(str(OUT_DOCX))
    return {"tables": table_idx, "figures": fig_idx,
            "headings": heading_seq, "table_font_pt": table_fonts}


def convert_to_pdf():
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        d = word.Documents.Open(str(OUT_DOCX), ReadOnly=True, AddToRecentFiles=False)
        d.ExportAsFixedFormat(str(OUT_PDF), 17)
        pages = int(d.ComputeStatistics(2))
        words = int(d.ComputeStatistics(0))
        d.Close(False)
    finally:
        word.Quit()
    return pages, words


def main():
    src_before = sha256(SRC)
    fig_before = [sha256(p) for p in FIGURES]
    info = build()
    wpages, wwords = convert_to_pdf()
    src_after = sha256(SRC)
    fig_after = [sha256(p) for p in FIGURES]
    assert src_before == src_after, "source changed during build"
    assert fig_before == fig_after, "figures changed during build"

    import pymupdf
    pdf = pymupdf.open(str(OUT_PDF))
    page_rows = []
    line_nums = []
    for i, pg in enumerate(pdf, 1):
        txt = re.sub(r"\s+", " ", pg.get_text()).strip()
        page_rows.append({"page": i, "chars": len(txt), "head": txt[:150]})
        for x0, y0, x1, y1, w, *_ in pg.get_text("words"):
            if w.isdigit() and x0 < 58 and y1 < pg.rect.height - 50:
                line_nums.append(int(w))
    pdf_pages = len(pdf)
    pdf_text = "\n".join(pg.get_text() for pg in pdf)
    pdf.close()

    # locate where back matter starts (Tables heading) and where Figure legends start
    page_of_tables = next((r["page"] for r in page_rows if "Table 1." in r["head"] or "Tables" in r["head"]), None)
    page_of_figleg = next((r["page"] for r in page_rows if "Figure legends" in r["head"]), None)
    page_of_refs = next((r["page"] for r in page_rows if "References" in r["head"]), None)

    meta = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "journal": "Journal of Applied Statistics (Taylor & Francis / Routledge)",
        "article_type": "Research Article (single-anonymized main manuscript)",
        "source": {"file": SRC.name, "sha256": src_before, "bytes": SRC.stat().st_size, "lines": len(SRC.read_text(encoding="utf-8").splitlines())},
        "figures": [{"file": p.name, "sha256": sha256(p), "bytes": p.stat().st_size} for p in FIGURES],
        "outputs": {
            "docx": {"file": OUT_DOCX.name, "sha256": sha256(OUT_DOCX), "bytes": OUT_DOCX.stat().st_size},
            "pdf": {"file": OUT_PDF.name, "sha256": sha256(OUT_PDF), "bytes": OUT_PDF.stat().st_size},
        },
        "word_pages": wpages, "word_words": wwords, "pdf_pages": pdf_pages,
        "page_of_refs": page_of_refs,
        "page_of_tables": page_of_tables,
        "page_of_figleg": page_of_figleg,
        "line_numbers": {"count": len(line_nums),
                         "min": min(line_nums) if line_nums else None,
                         "max": max(line_nums) if line_nums else None,
                         "continuous": (bool(line_nums) and
                                        sorted(line_nums) == list(range(2, max(line_nums) + 1)))},
        "build": info,
        "format": {
            "page": "A4", "margins_cm": 2.54, "font": "Times New Roman", "body_pt": BODY_PT,
            "body_line_spacing": LINE_BODY, "caption_pt": CAPTION_PT, "caption_line_spacing": 1.15,
            "figure_width_cm": FIG_WIDTH_CM, "line_numbers": "continuous, left margin",
            "footer": "Page X of Y",
        },
        "pages": page_rows,
    }
    META_JSON.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"word_pages": wpages, "word_words": wwords, "pdf_pages": pdf_pages,
                      "line_nums": meta["line_numbers"], "build": info,
                      "page_of_refs": page_of_refs, "page_of_tables": page_of_tables,
                      "page_of_figleg": page_of_figleg}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
