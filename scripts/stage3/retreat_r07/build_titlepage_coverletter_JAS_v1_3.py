# -*- coding: utf-8 -*-
"""Build JAS v1.3 Title Page and Cover Letter DOCX (+ verification PDFs) from the
Markdown sources, with static content checks and hashes.

Sources (read-only):
  论文流水线/阶段3-B-韩国工作事故统计测量审计/Title_Page_JAS_v1.3_2026-12-31.md
  论文流水线/阶段3-B-韩国工作事故统计测量审计/Cover_Letter_JAS_v1.3_2026-12-31.md
Outputs:
  论文流水线/阶段3-B-韩国工作事故统计测量审计/Title_Page_JAS_v1.3_2026-12-31.docx
  论文流水线/阶段3-B-韩国工作事故统计测量审计/Cover_Letter_JAS_v1.3_2026-12-31.docx
  _src/round027_korea/stage3/retreat_r07/Title_Page_JAS_v1.3_check.pdf
  _src/round027_korea/stage3/retreat_r07/Cover_Letter_JAS_v1.3_check.pdf
  _src/round027_korea/stage3/retreat_r07/titlepage_coverletter_JAS_v1.3_meta.json
"""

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
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
R07 = BASE / "_src" / "round027_korea" / "stage3" / "retreat_r07"

MS = S3 / "Manuscript_en_v1_3_JAS.md"
MS_SHA = "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c"
MS_BYTES = 54934
TP_MD = S3 / "Title_Page_JAS_v1.3_2026-12-31.md"
CL_MD = S3 / "Cover_Letter_JAS_v1.3_2026-12-31.md"
TP_DOCX = S3 / "Title_Page_JAS_v1.3_2026-12-31.docx"
CL_DOCX = S3 / "Cover_Letter_JAS_v1.3_2026-12-31.docx"
TP_PDF = R07 / "Title_Page_JAS_v1.3_check.pdf"
CL_PDF = R07 / "Cover_Letter_JAS_v1.3_check.pdf"
OUT = R07 / "titlepage_coverletter_JAS_v1.3_meta.json"

FONT = "Times New Roman"
TOKEN_RE = re.compile(r"(\*\*.+?\*\*|`[^`]+`|\$[^$]+\$)")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_run_font(run, size=11.5, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(k), FONT)


def add_rich_text(par, text, size=11.5, base_bold=False):
    text = text.replace("\u00a0", " ")
    pos = 0
    for m in TOKEN_RE.finditer(text):
        if m.start() > pos:
            r = par.add_run(text[pos:m.start()])
            set_run_font(r, size=size, bold=base_bold)
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            r = par.add_run(tok[2:-2])
            set_run_font(r, size=size, bold=True)
        elif tok.startswith("`"):
            r = par.add_run(tok[1:-1])
            set_run_font(r, size=size, bold=base_bold)
        else:
            r = par.add_run(tok[1:-1])
            set_run_font(r, size=size, bold=base_bold, italic=True)
        pos = m.end()
    if pos < len(text):
        r = par.add_run(text[pos:])
        set_run_font(r, size=size, bold=base_bold)


def paragraph(doc, text="", size=11.5, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT,
              before=0, after=8, line=1.25, keep_together=True, keep_next=False):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    pf.keep_together = keep_together
    pf.keep_with_next = keep_next
    if text:
        add_rich_text(p, text, size=size, base_bold=bold)
    return p


def add_footer(section):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Page ")
    set_run_font(r1, size=9)
    for instr in ("PAGE", "NUMPAGES"):
        fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "
        fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
        r = p.add_run(); set_run_font(r, size=9)
        r._r.append(fld1); r._r.append(it); r._r.append(fld2)
        if instr == "PAGE":
            rmid = p.add_run(" of "); set_run_font(rmid, size=9)


def build_doc(src: Path, dst: Path, title: str, subject: str):
    lines = src.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
    sec.top_margin = sec.bottom_margin = Cm(2.54)
    sec.left_margin = sec.right_margin = Cm(2.54)
    add_footer(sec)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(11.5)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    n_para = 0
    for raw in lines:
        s = raw.strip()
        if not s or s == "---":
            continue
        if s.startswith("# "):
            paragraph(doc, s[2:].strip(), size=14, bold=True,
                      align=WD_ALIGN_PARAGRAPH.LEFT, before=0, after=12, line=1.15,
                      keep_next=True)
        else:
            paragraph(doc, s, size=11.5, align=WD_ALIGN_PARAGRAPH.LEFT,
                      before=0, after=8, line=1.25, keep_together=False)
        n_para += 1
    doc.core_properties.title = title
    doc.core_properties.author = ID_AUTHOR_FULL
    doc.core_properties.subject = subject
    doc.core_properties.comments = ""
    doc.save(str(dst))
    return {"paragraphs": n_para}


def convert_pdf(src: Path, dst: Path):
    import win32com.client as win32
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
        doc.ExportAsFixedFormat(str(dst), 17)
        pages = doc.ComputeStatistics(2)
        words = doc.ComputeStatistics(0)
        doc.Close(False)
    finally:
        word.Quit()
    return {"pages": int(pages), "words": int(words)}


def docx_text(path: Path) -> str:
    d = Document(str(path))
    return "\n".join(p.text for p in d.paragraphs if p.text.strip())


def md_plain_lines(path: Path):
    out = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s == "---":
            continue
        if s.startswith("# "):
            out.append(s[2:].strip())
        else:
            out.append(s.replace("**", ""))
    return out


def wc_words(s: str) -> int:
    return len(re.findall(r"[A-Za-z0-9\u00C0-\u017F][A-Za-z0-9\u00C0-\u017F'\-\u2019.]*", s))


def section_words(ms_text: str) -> dict:
    bounds = {
        "introduction": ("## 1. Introduction", "## 2. Methods"),
        "methods": ("## 2. Methods", "## 3. Results"),
        "results": ("## 3. Results", "## 4. Discussion"),
        "discussion": ("## 4. Discussion", "## 5. Conclusions"),
        "conclusions": ("## 5. Conclusions", "## Declarations"),
    }
    out = {}
    for k, (a, b) in bounds.items():
        out[k] = len(ms_text[ms_text.index(a):ms_text.index(b)].split())
    return out


def main():
    ms_raw = MS.read_bytes()
    assert hashlib.sha256(ms_raw).hexdigest() == MS_SHA, "manuscript sha changed"
    assert len(ms_raw) == MS_BYTES, "manuscript bytes changed"
    ms_text = ms_raw.decode("utf-8").replace("\r\n", "\n")

    m = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", ms_text, re.S)
    abstract = m.group(1).strip()
    keywords = [k.strip() for k in m.group(2).strip().split(";")]
    assert len(abstract.split()) == 182, len(abstract.split())
    assert len(keywords) == 6, len(keywords)
    kw_line = "; ".join(keywords)
    sec_wc = section_words(ms_text)
    assert sec_wc == {"introduction": 553, "methods": 1685, "results": 2074,
                      "discussion": 1065, "conclusions": 185}, sec_wc
    assert sum(sec_wc.values()) == 5562, sec_wc
    body_words = len(ms_text[ms_text.index("## 1. Introduction"):ms_text.index("## Declarations")].split())
    assert body_words == 5562, body_words
    refs_block = ms_text[ms_text.index("## References"):ms_text.index("## Tables")]
    ref_lines = [l for l in refs_block.splitlines()[1:] if l.strip()]
    assert len(ref_lines) == 20, len(ref_lines)
    jas_refs = [l for l in ref_lines if "*Journal of Applied Statistics*" in l]
    assert len(jas_refs) == 3, len(jas_refs)
    ms_title = ms_text.splitlines()[0][2:].strip()
    assert ms_title == ("Six measurement operators for auditing official statistics: "
                        "application to South Korea's work accident series, 1998-2025")
    n_tables = len(re.findall(r"^### Table \d", ms_text, re.M))
    n_figures = len(re.findall(r"^\*\*Figure \d\.\*\*", ms_text, re.M))
    assert n_tables == 4 and n_figures == 3, (n_tables, n_figures)

    tp_sha_before, cl_sha_before = sha256(TP_MD), sha256(CL_MD)

    build_doc(TP_MD, TP_DOCX, "Title Page - JAS Research Article v1.3",
              "Journal of Applied Statistics submission, 31 December 2026")
    build_doc(CL_MD, CL_DOCX, "Cover Letter - JAS Research Article v1.3",
              "Journal of Applied Statistics submission, 31 December 2026")
    tp_pdf = convert_pdf(TP_DOCX, TP_PDF)
    cl_pdf = convert_pdf(CL_DOCX, CL_PDF)

    checks = []

    def ck(name, cond, detail=""):
        checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
        if not cond:
            raise AssertionError(f"{name}: {detail}")

    tp_md = TP_MD.read_text(encoding="utf-8")
    cl_md = CL_MD.read_text(encoding="utf-8")
    tp_dx = docx_text(TP_DOCX)
    cl_dx = docx_text(CL_DOCX)

    # ---------------- Title Page ----------------
    for label, text in (("md", tp_md), ("docx", tp_dx)):
        ck(f"tp_{label}_title", ms_title in text)
        ck(f"tp_{label}_article_type", "Research Article" in text)
        ck(f"tp_{label}_short_title", "Short title" in text
           and "Six measurement operators for auditing official statistics" in text)
        ck(f"tp_{label}_keywords_line", kw_line in text)
        ck(f"tp_{label}_single_author", (ID_AUTHOR_FULL + " (corresponding author)") in text)
        ck(f"tp_{label}_orcid_wang", ID_ORCID in text)
        ck(f"tp_{label}_email", ID_EMAIL in text)
        ck(f"tp_{label}_affiliation",
           "School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China" in text)
        ck(f"tp_{label}_repo",
           ("https://github.com/" + ID_REPO_OWNER + "/korea-enara-work-accident-statistics-measurement-audit") in text)
        ck(f"tp_{label}_strobe", "STROBE" in text)
        ck(f"tp_{label}_wordcounts",
           "5,562" in text and "553" in text and "1,685" in text and "2,074" in text
           and "1,065" in text and "185" in text and "182 words" in text
           and "6 keywords" in text and "4 tables" in text and "3 figures" in text
           and "20 references" in text)
        ck(f"tp_{label}_selfcites_note", "3 articles published in Journal of Applied Statistics" in text)
        ck(f"tp_{label}_credits_single", "The author read and approved the final manuscript." in text)
        ck(f"tp_{label}_ai_disclosure",
           "Declaration of generative AI and AI-assisted technologies" in text
           and "author takes full responsibility for the final manuscript" in text)
        ck(f"tp_{label}_decls",
           all(s in text for s in ["Funding:", "Competing interests:", "Ethics approval and consent to participate:",
                                   "Consent for publication:", "Data availability statement:",
                                   "Code availability statement:", "Reporting guideline:", "Acknowledgements:",
                                   "Supplementary material:", "Submission declaration:"]))
        ck(f"tp_{label}_no_yang", ID_COAUTHOR not in text)
        ck(f"tp_{label}_no_yang_orcid", "0000-0002-2849-2786" not in text)
        ck(f"tp_{label}_no_first_author", "first author" not in text.lower())
        ck(f"tp_{label}_no_second_author", "second author" not in text.lower())
        ck(f"tp_{label}_no_old_journal", "Occupational and Environmental Medicine" not in text
           and "oemed" not in text.lower() and "Journal of Public Health" not in text)
        ck(f"tp_{label}_no_placeholders", "TODO" not in text and "TBD" not in text)
        if label == "docx":
            ck("tp_docx_no_markdown_artifacts", "**" not in text and "`" not in text)

    ck("tp_md_single_corresponding_word", tp_md.count("**Corresponding author:**") == 1)
    ck("tp_md_author_heading_singular", "**Author**" in tp_md and "**Authors**" not in tp_md)

    # ---------------- Cover Letter ----------------
    for label, text in (("md", cl_md), ("docx", cl_dx)):
        ck(f"cl_{label}_date", "31 December 2026" in text)
        ck(f"cl_{label}_journal", "Journal of Applied Statistics" in text)
        ck(f"cl_{label}_publisher", "Taylor & Francis / Routledge" in text)
        ck(f"cl_{label}_title", ms_title in text)
        ck(f"cl_{label}_research_article", "Research Article" in text)
        ck(f"cl_{label}_scope_quote_1",
           'the editorial policy is to publish rigorous, clear and accessible papers on methods developed for real-life statistical problems' in text)
        ck(f"cl_{label}_scope_quote_2",
           'a forum for communication among statisticians and practitioners for judicious application of statistical principles and innovations of statistical methodology motivated by current and important real-world examples across a wide range of disciplines' in text)
        ck(f"cl_{label}_scope_quote_3",
           'papers demonstrating creative development of statistical techniques based on a true challenge in a subject area are strongly encouraged' in text)
        ck(f"cl_{label}_operators", "rounding consistency (R)" in text and "rate decomposition (D)" in text
           and "component closure (C)" in text and "break direction (B)" in text
           and "metric divergence (M)" in text and "release lag (L)" in text)
        ck(f"cl_{label}_prior_disclosure",
           "Occupational and Environmental Medicine" in text and "oemed-2026-111700" in text
           and text.count("oemed-2026-111700") == 1)
        ck(f"cl_{label}_not_elsewhere", "not under consideration by any other journal" in text)
        ck(f"cl_{label}_selfcites_3names",
           all(n in text for n in ["Xu, Li, and Grannis (2022)", "Diop and Kengne (2024)", "Yang et al. (2026)"]))
        ck(f"cl_{label}_three_jas", "three articles published in the Journal of Applied Statistics" in text)
        ck(f"cl_{label}_key_numbers",
           all(k in text for k in ["132", "133", "10.9%", "3.69%", "12.21%", "7.126", "0.0939",
                                   "0.67%", "0.65%", "3.05%", "6.23%", "+3.05%", "-5.86%", "-2.99%",
                                   "-4.44%", "-1.50%", "156,660", "0.69%", "-2.32%",
                                   "19 of 27", "2007-2025", "36.67%", "78.79%", "+2.39%",
                                   "-27.78%", "+35.42%", "280"]))
        ck(f"cl_{label}_wordcounts",
           "5,562" in text and "182 words" in text and "6 keywords" in text
           and "4 tables" in text and "3 figures" in text and "20 references" in text)
        ck(f"cl_{label}_repo",
           ("https://github.com/" + ID_REPO_OWNER + "/korea-enara-work-accident-statistics-measurement-audit") in text)
        ck(f"cl_{label}_signature", (ID_AUTHOR_FULL + " (corresponding author)") in text)
        ck(f"cl_{label}_orcid", ID_ORCID in text)
        ck(f"cl_{label}_email", ID_EMAIL in text)
        ck(f"cl_{label}_anonymized", "The manuscript file is anonymized" in text)
        ck(f"cl_{label}_no_reviewer_suggestions", "No reviewer names are suggested" in text)
        ck(f"cl_{label}_no_yang", ID_COAUTHOR not in text)
        ck(f"cl_{label}_no_yang_orcid", "0000-0002-2849-2786" not in text)
        ck(f"cl_{label}_no_second_author", "second author" not in text.lower())
        ck(f"cl_{label}_no_placeholders", "TODO" not in text and "TBD" not in text)
        if label == "docx":
            ck("cl_docx_no_markdown_artifacts", "**" not in text and "`" not in text)

    # Every markdown line survives conversion into the DOCX paragraph stream
    for label, md_path, dx_text in (("tp", TP_MD, tp_dx), ("cl", CL_MD, cl_dx)):
        missing = [s for s in md_plain_lines(md_path) if s not in dx_text]
        ck(f"{label}_all_md_lines_in_docx", len(missing) == 0, f"missing={len(missing)}: {missing[:2]}")

    # numeric tokens in the cover letter that also occur in the manuscript (allow list for factual claims)
    ms_norm = ms_text.replace("\u2212", "-")
    cl_norm = cl_md.replace("\u2212", "-")
    cl_scan = cl_norm
    for pat in [r"https?://\S+", r"[\w.]+@[\w.]+", r"ORCID[^\n]*", r"oemed-2026-111700", r"221116"]:
        cl_scan = re.sub(pat, " ", cl_scan)
    cl_nums = sorted(set(re.findall(r"\d[\d,]*(?:\.\d+)?%?", cl_scan)))
    allowed_absent = {"31", "2026", "29", "5,562", "182", "6", "3", "4", "20", "5", "1", "9", "95", "1998"}
    absent = [n for n in cl_nums if n not in ms_norm and n not in allowed_absent
              and n.rstrip("%") not in ms_norm and n.replace(",", "") not in ms_norm]
    ck("cl_numbers_traceable_to_manuscript", len(absent) == 0, absent)

    ck("tp_source_sha_unchanged", sha256(TP_MD) == tp_sha_before, tp_sha_before[:16])
    ck("cl_source_sha_unchanged", sha256(CL_MD) == cl_sha_before, cl_sha_before[:16])
    ck("manuscript_sha_unchanged", sha256(MS) == MS_SHA, sha256(MS)[:16])

    failed = [c for c in checks if not c["ok"]]
    meta = {
        "title_page_md": {"path": str(TP_MD), "bytes": TP_MD.stat().st_size,
                          "lines": len(tp_md.splitlines()), "sha256": sha256(TP_MD)},
        "cover_letter_md": {"path": str(CL_MD), "bytes": CL_MD.stat().st_size,
                            "lines": len(cl_md.splitlines()), "sha256": sha256(CL_MD)},
        "title_page_docx": {"path": str(TP_DOCX), "bytes": TP_DOCX.stat().st_size,
                            "sha256": sha256(TP_DOCX),
                            "paragraphs": len([x for x in tp_dx.splitlines() if x.strip()])},
        "cover_letter_docx": {"path": str(CL_DOCX), "bytes": CL_DOCX.stat().st_size,
                              "sha256": sha256(CL_DOCX),
                              "paragraphs": len([x for x in cl_dx.splitlines() if x.strip()])},
        "title_page_pdf": {"path": str(TP_PDF), "pages": tp_pdf["pages"], "words": tp_pdf["words"],
                           "bytes": TP_PDF.stat().st_size, "sha256": sha256(TP_PDF)},
        "cover_letter_pdf": {"path": str(CL_PDF), "pages": cl_pdf["pages"], "words": cl_pdf["words"],
                             "bytes": CL_PDF.stat().st_size, "sha256": sha256(CL_PDF)},
        "manuscript": {"bytes": MS.stat().st_size, "sha256": MS_SHA, "lines": len(ms_text.splitlines()),
                       "abstract_words": len(abstract.split()), "keywords": len(keywords),
                       "section_words": sec_wc, "main_text_words": sum(sec_wc.values()),
                       "references": len(ref_lines), "jas_self_citations": len(jas_refs),
                       "tables": n_tables, "figures": n_figures},
        "checks_total": len(checks), "checks_failed": len(failed), "failed": failed,
        "checks": checks,
    }
    OUT.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: meta[k] for k in ("title_page_md", "cover_letter_md", "title_page_docx",
                                            "cover_letter_docx", "title_page_pdf", "cover_letter_pdf",
                                            "checks_total", "checks_failed", "failed")},
                     ensure_ascii=False, indent=2))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
