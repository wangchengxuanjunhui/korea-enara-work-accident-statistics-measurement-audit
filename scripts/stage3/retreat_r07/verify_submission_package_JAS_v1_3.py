# -*- coding: utf-8 -*-
"""Independent verification of the JAS v1.3 submission package (R-07, U21)."""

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

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
PKG = S3 / "投稿包_JAS_v1.3"
PDF_DIR = HERE / "pkg_JAS_v1_3_pdf"
OUT = HERE / "verify_submission_package_JAS_v1_3_result.json"
META = HERE / "build_submission_package_JAS_v1_3_meta.json"

from docx import Document  # noqa: E402
from PIL import Image  # noqa: E402
import pymupdf  # noqa: E402

checks = []


def ck(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:500]})


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def docx_text(path: Path) -> str:
    d = Document(str(path))
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                parts.append(c.text)
    return "\n".join(parts)


def docx_xml_all(path: Path) -> str:
    with zipfile.ZipFile(path) as z:
        return "\n".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist()
                         if n.endswith(".xml"))


def main():
    manifest = json.loads((PKG / "UPLOAD_MANIFEST.json").read_text(encoding="utf-8"))
    meta = json.loads(META.read_text(encoding="utf-8"))
    items = manifest["upload_items"]

    # --- 1. manifest & files ---
    ck("manifest_items_8", len(items) == 8, len(items))
    ck("manifest_total_sha_ok", all(i["sha256"] == sha256(PKG / i["file"]) for i in items),
       [(i["file"], i["sha256"] == sha256(PKG / i["file"])) for i in items])
    ck("manifest_bytes_ok", all(i["bytes"] == (PKG / i["file"]).stat().st_size for i in items))
    ck("manifest_date", manifest["date"] == "2026-12-31", manifest["date"])
    ck("manifest_journal_issn", manifest["issn"] == "0266-4763" and manifest["eissn"] == "1360-0532",
       (manifest["issn"], manifest["eissn"]))
    ck("manifest_ms_sha", manifest["source_manuscript_sha256"] ==
       "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
    ck("manifest_single_anonymized", "single-anonymized" in manifest["review_model"])
    backups = [PKG / "Figures" / f"Figure{i}.png" for i in range(1, 4)]
    ck("png_backups_3", all(p.exists() for p in backups))

    # --- 2. source hashes unchanged ---
    ck("src_ms_sha", sha256(S3 / "Manuscript_en_v1_3_JAS.md") ==
       "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
    ck("src_strobe_sha", sha256(S3 / "STROBE_checklist_en_v1_3_JAS.md") ==
       "89669989aab31d5552a74664aee46675d6f4ace39b59aeadce7f9bc6a6d436cc")
    ck("src_supp_sha", sha256(S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md") ==
       "ffc33f37ea135e9c75e1fed7fb6f87161f0dd3346925322a5a715ff1677ab95b")
    ck("tp_copy_identical", sha256(PKG / "Title_Page_JAS_v1.3_2026-12-31.docx") ==
       sha256(S3 / "Title_Page_JAS_v1.3_2026-12-31.docx") ==
       "605ba74872aaf7bbed2ef53362996b8cff3f6865bc941e62823df3d1872fcc48")
    ck("cl_copy_identical", sha256(PKG / "Cover_Letter_JAS_v1.3_2026-12-31.docx") ==
       sha256(S3 / "Cover_Letter_JAS_v1.3_2026-12-31.docx") ==
       "3db722381698cf1c306d09d1e74284351fd265be1382d6362d5f03b09afc4b51")
    ck("gateA_proof_unchanged", sha256(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx") ==
       "f297849301aabbe73d2febb0910d94e34906e48a69ec470719dbf52c11183037")

    # --- 3. DOCX hygiene (all 5) ---
    docx_names = ["Manuscript_en_v1_3_JAS.docx", "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx",
                  "STROBE_checklist_en_v1_3_JAS.docx", "Title_Page_JAS_v1.3_2026-12-31.docx",
                  "Cover_Letter_JAS_v1.3_2026-12-31.docx"]
    for nm in docx_names:
        p = PKG / nm
        with zipfile.ZipFile(p) as z:
            names = z.namelist()
            docxml = z.read("word/document.xml").decode("utf-8", "ignore")
        ck(f"hygiene_{nm}_no_comments", not any("comments" in n for n in names))
        ck(f"hygiene_{nm}_no_tracked", "<w:ins " not in docxml and "<w:del " not in docxml)
        ck(f"hygiene_{nm}_no_altchunk", "altChunk" not in docxml)
        ck(f"hygiene_{nm}_no_todo", all(k not in docxml for k in ("TODO", "TBD", "PLACEHOLDER")))

    # --- 4. anonymization of the three anonymized docs ---
    id_tokens = [ID_AUTHOR_NAME, ID_COAUTHOR, ID_EMAIL_DOMAIN, ID_AUTHOR, ID_ORCID,
                 "0000-0002-2849-2786", ID_REPO_OWNER, "github.com",
                 "School of Safety Engineering", "China University of Mining"]
    for nm in ("Manuscript_en_v1_3_JAS.docx", "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx",
               "STROBE_checklist_en_v1_3_JAS.docx"):
        p = PKG / nm
        xml_all = docx_xml_all(p)
        hits = {t: xml_all.count(t) for t in id_tokens if t in xml_all}
        ck(f"anon_{nm}_identity_zero", len(hits) == 0, hits)
        d = Document(str(p))
        ck(f"anon_{nm}_author_empty", (d.core_properties.author or "") == ""
           and (d.core_properties.last_modified_by or "") == "",
           f"author={d.core_properties.author!r}")
    # title page / cover letter carry identity by design (single author only)
    tp_xml = docx_xml_all(PKG / "Title_Page_JAS_v1.3_2026-12-31.docx")
    cl_xml = docx_xml_all(PKG / "Cover_Letter_JAS_v1.3_2026-12-31.docx")
    ck("tp_identity_present", all(t in tp_xml for t in
                                  (ID_AUTHOR_FULL, ID_EMAIL, ID_ORCID)))
    ck("cl_identity_present", all(t in cl_xml for t in
                                  (ID_AUTHOR_FULL, ID_EMAIL)))
    ck(("tp_single_author_no_" + ID_COAUTHOR.lower()), ID_COAUTHOR not in tp_xml and "second author" not in tp_xml.lower()
       and "sole author" not in tp_xml.lower())
    ck(("cl_single_author_no_" + ID_COAUTHOR.lower()), ID_COAUTHOR not in cl_xml and "second author" not in cl_xml.lower())
    tp_text = docx_text(PKG / "Title_Page_JAS_v1.3_2026-12-31.docx")
    cl_text = docx_text(PKG / "Cover_Letter_JAS_v1.3_2026-12-31.docx")
    ck("tp_wordcounts", all(s in tp_text for s in ("5,562", "182", "6 keywords", "4 tables", "3 figures", "20 references")))
    ck("cl_wordcounts", all(s in cl_text for s in ("5,562", "182", "6 keywords", "4 tables", "3 figures", "20 references")))

    # --- 5. manuscript DOCX content ---
    ms_p = PKG / "Manuscript_en_v1_3_JAS.docx"
    d = Document(str(ms_p))
    ms_paras = [p.text for p in d.paragraphs if p.text.strip()]
    ms_text = docx_text(ms_p)
    ck("ms_tables_4", len(d.tables) == 4, len(d.tables))
    ck("ms_cells_216", sum(1 for t in d.tables for r in t.rows for c in r.cells if c.text.strip()) == 216,
       sum(1 for t in d.tables for r in t.rows for c in r.cells if c.text.strip()))
    ms_xml = d.element.xml
    ck("ms_linenumbering", "lnNumType" in ms_xml)
    ck("ms_paras_130", len(ms_paras) == 130, len(ms_paras))
    ck("ms_title", "Six measurement operators for auditing official statistics: application to South Korea's work accident series, 1998-2025" in ms_text)
    for k in ["Abstract", "1. Introduction", "2. Methods", "3. Results", "4. Discussion",
              "5. Conclusions", "Declarations", "References", "Tables", "Figure legends",
              "Table 1.", "Table 2.", "Table 3.", "Table 4.",
              "Figure 1.", "Figure 2.", "Figure 3.",
              "133", "132", "10.9%", "3.69%", "12.21%", "7.126", "0.0939",
              "156,660", "0.6885%", "1.0069325", "2.577982",
              "19 of 27", "36.67%", "78.79%", "-27.78%", "35.42%",
              "21,420,560", "22,754,436", "e-Nara", "1514", "8102", "STROBE"]:
        ck(f"ms_has_{k[:24]}", k in ms_text, k)
    for k in ["TODO", "TBD", "PLACEHOLDER", "\\frac", "**", "`", "$$"]:
        ck(f"ms_absent_{k}", k not in ms_text, k)

    # identical content with Gate A proof docx (same builder, same source)
    proof = S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx"
    pd = Document(str(proof))
    proof_text = docx_text(proof)
    ck("ms_equals_gateA_proof_text", proof_text == ms_text,
       f"len {len(proof_text)} vs {len(ms_text)}")
    ck("ms_equals_gateA_proof_tables", len(pd.tables) == len(d.tables))

    # manuscript PDF page count and line numbers
    ms_pdf = PDF_DIR / "Manuscript_en_v1_3_JAS.pdf"
    pdf = pymupdf.open(str(ms_pdf))
    ck("ms_pdf_31_pages", len(pdf) == 31, len(pdf))
    full = "\n".join(pg.get_text() for pg in pdf)
    line_nums = re.findall(r"^\s*(\d{1,4})\s*$", full, re.M)
    ck("ms_pdf_has_line_numbers", len(line_nums) > 400, len(line_nums))
    pdf.close()

    # --- 6. Supplementary DOCX ---
    sup_p = PKG / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx"
    ds = Document(str(sup_p))
    sup_text = docx_text(sup_p)
    ck("supp_tables_18", len(ds.tables) == 18, len(ds.tables))
    ck("supp_cells_1263", sum(1 for t in ds.tables for r in t.rows for c in r.cells if c.text.strip()) == 1263,
       sum(1 for t in ds.tables for r in t.rows for c in r.cells if c.text.strip()))
    ck("supp_first_table_29x11", len(ds.tables[0].rows) == 29 and len(ds.tables[0].columns) == 11,
       (len(ds.tables[0].rows), len(ds.tables[0].columns)))
    ck("supp_heading_title", "Supplementary Tables S1 to S6" in sup_text)
    for i in range(1, 7):
        ck(f"supp_has_S{i}", f"Supplementary Table S{i}" in sup_text, f"S{i}")
    for k in ["Table_S1_full_series_1998_2025.csv", "ILOSTAT", "EMP_TEMP_SEX_AGE_NB_A_KOR.csv",
              "156,660", "2.577982", "1998", "2025"]:
        ck(f"supp_has_{k[:24]}", k in sup_text, k)
    for k in ["TODO", "PLACEHOLDER", "**", "`"]:
        ck(f"supp_absent_{k}", k not in sup_text, k)
    sup_pdf = PDF_DIR / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.pdf"
    pdf = pymupdf.open(str(sup_pdf))
    ck("supp_pdf_9_pages", len(pdf) == 9, len(pdf))
    over = []
    for i, pg in enumerate(pdf, 1):
        r = pg.rect
        for b in pg.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x1 > r.width - 20 or x0 < 20 or y1 > r.height - 15:
                over.append((i, round(x0, 1), round(x1, 1), round(y1, 1)))
    ck("supp_pdf_text_within_page", len(over) == 0, over[:10])
    sup_pages = len(pdf)
    pdf.close()

    # --- 7. STROBE checklist DOCX ---
    st_p = PKG / "STROBE_checklist_en_v1_3_JAS.docx"
    dt = Document(str(st_p))
    st_text = docx_text(st_p)
    ck("strobe_tables_1", len(dt.tables) == 1, len(dt.tables))
    main_tbl = dt.tables[0]
    ck("strobe_main_rows_35", len(main_tbl.rows) == 35, len(main_tbl.rows))
    ck("strobe_main_cols_5", len(main_tbl.columns) == 5, len(main_tbl.columns))
    for item in ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
                 "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b",
                 "14c", "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]:
        ck(f"strobe_item_{item}", any(r.cells[0].text.strip() == item for r in main_tbl.rows))
    ck("strobe_coverage_97_1", "97.1%" in st_text and "33/33" in st_text)
    ck("strobe_abstract_182", "182 words" in st_text)
    st_pdf = PDF_DIR / "STROBE_checklist_en_v1_3_JAS.pdf"
    pdf = pymupdf.open(str(st_pdf))
    ck("strobe_pdf_3_pages", len(pdf) == 3, len(pdf))
    st_over = []
    for i, pg in enumerate(pdf, 1):
        r = pg.rect
        for b in pg.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x1 > r.width - 20 or x0 < 20 or y1 > r.height - 15:
                st_over.append((i, round(x0, 1), round(x1, 1), round(y1, 1)))
    ck("strobe_pdf_text_within_page", len(st_over) == 0, st_over[:10])
    st_pages = len(pdf)
    pdf.close()

    # --- 8. Figures ---
    fig_src_names = [
        "Figure1_Korea_annual_series_breaks",
        "Figure2_Korea_rate_decline_denominator_closure",
        "Figure3_Korea_external_products_rule_steps",
    ]
    for i in range(1, 4):
        tif = PKG / "Figures" / f"Figure{i}.tif"
        im = Image.open(tif)
        dpi = im.info.get("dpi", (0, 0))
        ck(f"fig{i}_tif_600dpi", round(dpi[0]) == 600 and round(dpi[1]) == 600, dpi)
        ck(f"fig{i}_tif_rgb", im.mode == "RGB", im.mode)
        ck(f"fig{i}_tif_matches_src", sha256(tif) == sha256(S3 / "figures" / (fig_src_names[i - 1] + ".tif")))
        ck(f"fig{i}_png_backup_matches_src",
           (PKG / "Figures" / f"Figure{i}.png").exists()
           and sha256(PKG / "Figures" / f"Figure{i}.png") == sha256(S3 / "figures" / (fig_src_names[i - 1] + ".png")))

    # --- 9. meta cross-check ---
    ck("meta_ms_pages_31", meta["docs"]["manuscript"]["pages"] == 31)
    ck("meta_supp_pages", meta["docs"]["supplementary_tables"]["pages"] == sup_pages)
    ck("meta_strobe_pages", meta["docs"]["strobe_checklist"]["pages"] == st_pages)
    ck("meta_tables_match", len(d.tables) == 4 and len(ds.tables) == 18 and len(dt.tables) == 1)
    ck("meta_manifest_sha", meta["manifest_sha256"] == sha256(PKG / "UPLOAD_MANIFEST.json"))
    ck("meta_source_unchanged", meta["source_hashes_unchanged"] is True)

    failed = [c for c in checks if not c["ok"]]
    res = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "checks_total": len(checks),
        "checks_failed": len(failed),
        "failed": failed,
        "checks": checks,
        "package_summary": {
            "manuscript": {"pages": 31, "tables": 4, "sha256": sha256(ms_p)},
            "supplementary_tables": {"pages": sup_pages, "tables": 18, "sha256": sha256(sup_p)},
            "strobe": {"pages": st_pages, "tables": 1, "sha256": sha256(st_p)},
            "manifest_sha256": sha256(PKG / "UPLOAD_MANIFEST.json"),
        },
    }
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("generated", "checks_total", "checks_failed", "failed",
                                          "package_summary")}, ensure_ascii=False, indent=1))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
