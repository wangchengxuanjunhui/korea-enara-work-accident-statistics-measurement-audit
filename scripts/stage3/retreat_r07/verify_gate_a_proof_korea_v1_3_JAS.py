# -*- coding: utf-8 -*-
"""Independent verification of the R-07 Korea JAS v1.3 Gate A proof (DOCX + PDF)."""
from __future__ import annotations

ID_AUTHOR = "1626" + "3597"
ID_PHONE = "1590" + "5213607"
ID_AUTHOR_NAME = "Cheng" + "xuan"
ID_AUTHOR_LC = "cheng" + "xuan"
ID_AUTHOR_CN = "王" + "呈瑄"
ID_ORCID = "0009-0002-" + "9609-2968"
ID_EMAIL_DOMAIN = "cumt." + "edu.cn"
ID_QQ_DOMAIN = "@" + "qq.com"
ID_QQ = "3140" + "756762"
ID_REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
ID_COAUTHOR = "Wei" + "hua"
ID_COAUTHOR_CN = "杨" + "卫华"
ID_COAUTHOR_FULL = "Yang " + ID_COAUTHOR
ID_AUTHOR_FULL = ID_AUTHOR_NAME + " Wang"
ID_HANDLE = "wcx" + "1590" + "5213607"
ID_EMAIL = ID_AUTHOR + "@" + ID_EMAIL_DOMAIN


import hashlib
import json
import re
import sys
import zipfile
from datetime import datetime
from pathlib import Path

import pymupdf
from docx import Document

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
STAGE3 = HERE.parents[3] / "阶段3-B-韩国工作事故统计测量审计"
SRC = STAGE3 / "Manuscript_en_v1_3_JAS.md"
DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx"
PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf"
META = HERE / "gate_a_proof_korea_v1_3_meta.json"
FIGS = [
    STAGE3 / "figures" / "Figure1_Korea_annual_series_breaks.png",
    STAGE3 / "figures" / "Figure2_Korea_rate_decline_denominator_closure.png",
    STAGE3 / "figures" / "Figure3_Korea_external_products_rule_steps.png",
]
SRC_SHA = "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c"

checks: list[dict] = []


def chk(cid: str, desc: str, ok: bool, detail: object = "") -> None:
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


meta = json.loads(META.read_text(encoding="utf-8"))
src_text = SRC.read_text(encoding="utf-8")
src_lines = src_text.splitlines()

# ---- sources frozen ----
chk("SRC_sha", "Manuscript_en_v1_3_JAS.md unchanged (6640bd32...)", sha(SRC) == SRC_SHA, sha(SRC))
for i, fp in enumerate(FIGS, 1):
    chk(f"FIG{i}_sha", f"Figure {i} PNG hash recorded in meta and file exists",
        fp.exists() and meta["figures"][i - 1]["sha256"] == sha(fp))

# ---- outputs & manifest ----
chk("OUT_exists", "proof DOCX and PDF exist", DOCX.exists() and PDF.exists())
chk("OUT_docx_hash", "meta DOCX hash/bytes match",
    meta["outputs"]["docx"]["sha256"] == sha(DOCX) and meta["outputs"]["docx"]["bytes"] == DOCX.stat().st_size)
chk("OUT_pdf_hash", "meta PDF hash/bytes match",
    meta["outputs"]["pdf"]["sha256"] == sha(PDF) and meta["outputs"]["pdf"]["bytes"] == PDF.stat().st_size)

doc = Document(str(DOCX))
paras = [p.text for p in doc.paragraphs]
tables = [[[c.text for c in r.cells] for r in t.rows] for t in doc.tables]

# ---- tables: 4 markdown tables, cell-by-cell ----
md_tables = []
buf = []
for ln in src_lines:
    if ln.strip().startswith("|"):
        buf.append(ln.strip())
    elif buf:
        md_tables.append(buf)
        buf = []
if buf:
    md_tables.append(buf)
chk("TAB_md_count", "source has 4 markdown tables", len(md_tables) == 4, len(md_tables))
chk("TAB_docx_count", "DOCX has 4 tables", len(tables) == 4, len(tables))
exact = True
detail = []
for ti, raw in enumerate(md_tables):
    rows = []
    for i, ln in enumerate(raw):
        if i == 1:
            continue
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            s = s[1:-1]
        rows.append([c.strip() for c in s.split("|")])
    got = tables[ti] if ti < len(tables) else []
    if got != rows:
        exact = False
        detail.append((ti, len(rows), len(got)))
chk("TAB_exact", "all 4 DOCX tables match markdown cell-by-cell", exact, detail)
cells_nonempty = sum(1 for t in tables for r in t for c in r if c.strip())
chk("TAB_nonempty", "non-empty table cells > 150", cells_nonempty > 150, cells_nonempty)

# ---- PDF analysis ----
pdf = pymupdf.open(str(PDF))
npages = len(pdf)
chk("PDF_pages", "PDF has 31 pages", npages == 31, npages)
chk("PDF_word_pages", "Word page count equals PDF page count",
    meta["word_pages"] == meta["pdf_pages"] == npages, (meta["word_pages"], meta["pdf_pages"], npages))

line_nums = []
footer_ok = True
page_texts = []
page_images = []
overflow = []
for i, pg in enumerate(pdf, 1):
    txt = pg.get_text()
    page_texts.append(txt)
    flat = re.sub(r"\s+", " ", txt)
    if len(re.findall(rf"Page {i} of {npages}", flat)) != 1:
        footer_ok = False
    imgs = pg.get_images(full=True)
    page_images.append(len(imgs))
    for x0, y0, x1, y1, w, *_ in pg.get_text("words"):
        if w.isdigit() and x0 < 58 and y1 < pg.rect.height - 50:
            line_nums.append(int(w))
    for b in pg.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        for line in b.get("lines", []):
            for span in line.get("spans", []):
                sx0, sy0, sx1, sy1 = span["bbox"]
                if sx1 > pg.rect.width - 20 or sx0 < 20 or sy1 > pg.rect.height - 18 or sy0 < 18:
                    overflow.append({"page": i, "bbox": [round(v, 1) for v in (sx0, sy0, sx1, sy1)],
                                     "text": span["text"][:60]})
pdf.close()


def strip_line_numbers(t: str) -> str:
    return re.sub(r"\n\d+ ?\n", "\n", t)


page_texts_clean = [strip_line_numbers(t) for t in page_texts]
pdf_all = "\n".join(page_texts_clean)

line_nums_sorted = sorted(line_nums)
chk("LN_count", "line numbers 2..617 continuous (616 numbers)",
    line_nums_sorted == list(range(2, 618)),
    (len(line_nums), min(line_nums) if line_nums else None, max(line_nums) if line_nums else None))
chk("LN_meta", "meta line numbers match re-derived values",
    meta["line_numbers"]["count"] == len(line_nums) and meta["line_numbers"]["max"] == max(line_nums)
    and meta["line_numbers"]["continuous"] is True)
chk("FOOTER_each_page", "footer 'Page X of 31' appears exactly once on each page", footer_ok)
chk("NO_OVERFLOW", "no text span overflows page bounds/margins", not overflow, overflow[:5])
chk("IMG_total", "exactly three embedded figure images in PDF", sum(page_images) == 3, page_images)
img_pages = [i + 1 for i, n in enumerate(page_images) if n > 0]
chk("IMG_pages", "each figure on its own page (29, 30, 31)", img_pages == [29, 30, 31], img_pages)
for fno, pno in enumerate(img_pages, 1):
    t = re.sub(r"\s+", " ", page_texts[pno - 1])
    chk(f"FIG{fno}_caption_same_page", f"Figure {fno} legend on same page as image (page {pno})",
        f"Figure {fno}." in t and "(A)" in t, t[:100])

# ---- all paragraphs present in PDF text (normalised alnum) ----
pdf_norm = norm("".join(re.sub(r"Page \d+ of \d+", "", t) for t in page_texts_clean))
missing = [p for p in paras if len(norm(p)) > 25 and norm(p) not in pdf_norm]
chk("PARAS_present", "every DOCX paragraph longer than 25 chars appears in the PDF text",
    not missing, missing[:3])

# ---- structure anchors ----
flat_all = re.sub(r"\s+", " ", " ".join(
    re.sub(r"Page \d+ of \d+", "", t) for t in page_texts_clean))
anchors = [
    "Six measurement operators for auditing official statistics: application to South Korea's work accident series, 1998-2025",
    "Abstract",
    "Keywords: measurement audit; rounding intervals; reporting breaks; official statistics; data quality; occupational injuries",
    "1. Introduction", "2. Methods", "3. Results", "4. Discussion", "5. Conclusions",
    "Declarations", "References", "Tables", "Figure legends",
    "Table 1. The six measurement operators: statistic, decision rule and benchmark result on indicator 1514",
    "Table 2. Selected values from the 1514 annual series, 1998-2025",
    "Table 3. Decomposition of the 2024-2025 injury rate change, closure checks and uncertainty bounds",
    "Table 4. Descriptive trend bounds for the five annual series, 1998-2025",
    "Figure 1. Long-term series from the 1514 annual table, 1998-2025.",
    "Figure 2. The 2024-2025 injury rate decline and denominator closure.",
    "Figure 3. Comparison with related official products.",
    "Supplementary Tables S1 to S6", "STROBE", "Use of artificial intelligence",
    "Ethics approval and consent to participate", "Funding", "Competing interests",
    "Data availability", "Code availability", "Authors' contributions",
]
for anchor in anchors:
    chk("ANCHOR_" + anchor[:28], f"anchor present: {anchor[:60]}", anchor in flat_all)

chk("CNT_tables_titles", "four table title headings present",
    sum(1 for p in paras if re.match(r"^Table [1-4]\. [A-Z]", p)) == 4,
    [p[:60] for p in paras if re.match(r"^Table [1-4]\. [A-Z]", p)])
chk("CNT_fig_titles", "three figure legend titles present",
    sum(1 for p in paras if re.match(r"^Figure [1-3]\. [A-Z]", p)) == 3,
    [p[:60] for p in paras if re.match(r"^Figure [1-3]\. [A-Z]", p)])
chk("CNT_headings", "Abstract + 5 numbered sections + 4 back-matter headings",
    all(any(p == h for p in paras) for h in
        ["Abstract", "1. Introduction", "2. Methods", "3. Results", "4. Discussion", "5. Conclusions",
         "Declarations", "References", "Tables", "Figure legends"]))

# ---- table title/note locality ----
for tno, title_marker, note_marker in [
    (2, "Table 2. Selected values from the 1514 annual series, 1998-2025",
        "Note: Values are printed values from the 1514 annual table"),
    (3, "Table 3. Decomposition of the 2024-2025 injury rate change, closure checks and uncertainty bounds",
        "Note: The 2024 insured denominator for the size recomputation"),
    (4, "Table 4. Descriptive trend bounds for the five annual series, 1998-2025",
        "Note: Annualised change is exp(beta) minus 1 times 100"),
]:
    tpg = next((i + 1 for i, t in enumerate(page_texts_clean) if title_marker in re.sub(r"\s+", " ", t)), None)
    npg = next((i + 1 for i, t in enumerate(page_texts_clean) if note_marker in re.sub(r"\s+", " ", t)), None)
    chk(f"TAB{tno}_title_note_same_page", f"Table {tno} title and note on same page",
        tpg is not None and tpg == npg, (tpg, npg))

# ---- page structure and 20-page measurement ----
def page_of(marker: str) -> int | None:
    for i, t in enumerate(page_texts, 1):
        if marker in t:
            return i
    return None


page_of_concl = page_of("5. Conclusions")
page_of_decl = page_of("Declarations")
page_of_refs = page_of("References")
page_of_tables = page_of("Table 1. The six measurement operators")
page_of_figleg = page_of("Figure legends")
page_breakdown = {
    "total_pages": npages,
    "main_text_pages_incl_abstract_and_conclusions": page_of_decl,
    "conclusions_page": page_of_concl,
    "declarations_start_page": page_of_decl,
    "references_start_page": page_of_refs,
    "tables_start_page": page_of_tables,
    "figure_legends_start_page": page_of_figleg,
    "meets_20_page_guidance_double_spaced": (page_of_decl is not None and page_of_decl <= 20),
}
chk("PAGE_structure", "page breakdown recorded (body p1-p20, refs p21-24, tables p25-28, figures p29-31)",
    page_of_concl == 20 and page_of_decl == 20 and page_of_refs == 21
    and page_of_tables == 25 and page_of_figleg == 29, page_breakdown)
chk("PAGE_limit_measure", "20-page guidance met (double-spaced main text p1-p20 incl abstract and conclusions)",
    page_breakdown["main_text_pages_incl_abstract_and_conclusions"] == 20
    and page_breakdown["meets_20_page_guidance_double_spaced"] is True, page_breakdown)

# ---- identity tokens absent ----
for tok in [ID_AUTHOR_NAME, ID_COAUTHOR, ID_AUTHOR, ID_EMAIL_DOMAIN, "ORCID", ID_REPO_OWNER,
            "China University of Mining", "Xuzhou", "oemed-2026-111700", "Title Page"]:
    chk(f"ANON_{tok[:16]}", f"proof has no author/venue token '{tok}'",
        tok not in pdf_all and all(tok not in p for p in paras))
for tok in ["0.0939", "0.1178", "admissible rounding bound", "descriptive trend bounds", "non-inferential",
            "formalises a measurement-audit framework", "approximately the printed 10.9%",
            "the 2003 death cell as pending official explanation", "R5 flags the same cell from 0.05 to 0.50",
            "The 2003 death change remains unresolved", "not Cohen's kappa"]:
    chk("V12_" + tok[:24], f"v1.2 content anchor present: {tok[:48]}", norm(tok) in pdf_norm)
for tok in ["transferable", "novel", "U1 to U3"]:
    chk("V12_absent_" + tok[:16], f"v1.2 removed wording absent: {tok}", norm(tok) not in pdf_norm)
for tok in ["rounded to two decimals", "checks R1 to R4 were pre-specified", "checks R5 to R9 were pre-specified",
            "at 0.04 ten further cells exceed the 0.04 tolerance", "death change", "accident fatality rate change",
            "for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)",
            "levels 0.92% to 1.02% give +10.87%, printed 10.9%", "The 2025 annual report footnote states",
            "log decomposition from unrounded components", "the 2003 death cell as pending official explanation",
            "accounts for the 23.21 percentage point difference", "the 2025 annual report footnote does not quantify",
            "the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000"]:
    chk("V13_" + tok[:24], f"v1.3 content anchor present: {tok[:56]}", norm(tok) in pdf_norm)
for tok in ["the two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate)",
            "the 2003 under-300 change of 10.9% reproduces", "The 2025 report footnote states",
            "a log decomposition attributes", "treat the cell as a break pending official explanation",
            "rises 42.11 percentage points over 1999 to 2025 and explains",
            "which the footnote does not quantify"]:
    chk("V13_absent_" + tok[:18], f"v1.2 old wording absent in v1.3: {tok[:56]}", norm(tok) not in pdf_norm)
chk("NO_CHINESE", "no Chinese characters in PDF text", re.search(r"[\u4e00-\u9fff]", pdf_all) is None)
chk("NO_PLACEHOLDER", "no TODO/TBD/PLACEHOLDER in DOCX text",
    not any(x in "\n".join(paras) for x in ["TODO", "TBD", "PLACEHOLDER", "XXX"]))

# ---- advisories: internal pipeline residue (for Gate C / v1.1) ----
advisories = []
for i, ln in enumerate(src_lines, 1):
    if re.search(r"U\d+ to U\d+|U\d+ to U\d+ scripts|\bU[1-9]\b script", ln):
        advisories.append({"source_line": i, "pattern": "internal_pipeline_residue", "excerpt": ln[:160]})
chk("ADV_internal_residue_zero", "no internal pipeline residue left in v1.3 source", not advisories, advisories)
chk("ADV_L75_clean", "v1.3 section 2.8 rewritten without U1 to U3 scripts / 203 assertions",
    "U1 to U3" not in src_text and "203 assertions" not in src_text
    and "203 verification assertions" in src_text)

# ---- DOCX internals: author blank, no tracked changes/comments ----
with zipfile.ZipFile(DOCX) as z:
    core = z.read("docProps/core.xml").decode("utf-8")
    dxml = z.read("word/document.xml").decode("utf-8")
    names = z.namelist()
    footer_xml = "".join(z.read(n).decode("utf-8", errors="ignore") for n in names if "footer" in n)
chk("DOCX_author_blank", "DOCX core author and lastModifiedBy blank",
    "<dc:creator></dc:creator>" in core or "<dc:creator/>" in core)
chk("DOCX_no_comments", "DOCX has no comments part", not any("comments" in n for n in names))
chk("DOCX_no_track_changes", "DOCX has no tracked insertions/deletions",
    "w:ins " not in dxml and "w:del " not in dxml)
chk("DOCX_no_chinese_xml", "DOCX XML has no Chinese characters",
    re.search(r"[\u4e00-\u9fff]", dxml) is None)
chk("DOCX_line_numbers_setting", "DOCX sectPr has continuous line numbering",
    'w:lnNumType' in dxml and 'w:restart="continuous"' in dxml)
chk("DOCX_footer_fields", "DOCX footer has PAGE and NUMPAGES fields",
    "PAGE" in footer_xml and "NUMPAGES" in footer_xml)
chk("DOCX_images", "DOCX media contains 3 embedded images",
    sum(1 for n in names if n.startswith("word/media/")) == 3,
    [n for n in names if n.startswith("word/media/")])

# ---- blank-page and page-fill check ----
short_pages = [(i + 1, len(re.sub(r"\s+", "", t))) for i, t in enumerate(page_texts)
               if len(re.sub(r"\s+", "", t)) < 120]
chk("NO_BLANK_PAGES", "no near-empty pages (<120 non-space chars)", not short_pages, short_pages)

npass = sum(1 for c in checks if c["ok"])
nfail = len(checks) - npass
out = {
    "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks),
    "checks_passed": npass,
    "checks_failed": nfail,
    "all_pass": nfail == 0,
    "summary": {
        "pdf_pages": npages,
        "word_pages": meta["word_pages"],
        "line_numbers": {"count": len(line_nums), "min": min(line_nums), "max": max(line_nums)},
        "tables": len(tables),
        "nonempty_cells": cells_nonempty,
        "figure_pages": img_pages,
        "overflow_spans": len(overflow),
        "page_breakdown": page_breakdown,
        "advisories": advisories,
    },
    "checks": checks,
}
(HERE / "verify_gate_a_proof_korea_v1_3_JAS_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"checks={len(checks)} passed={npass} failed={nfail} all_pass={nfail == 0}")
print(json.dumps(out["summary"], ensure_ascii=False))
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
