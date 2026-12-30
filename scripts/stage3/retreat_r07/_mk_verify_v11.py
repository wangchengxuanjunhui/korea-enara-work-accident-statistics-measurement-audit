from pathlib import Path
src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\verify_gate_a_proof_korea_v1_JAS.py")
t = src.read_text(encoding="utf-8")
reps = [
    ("R-07 Korea JAS v1 Gate A proof", "R-07 Korea JAS v1.1 Gate A proof"),
    ('SRC = STAGE3 / "Manuscript_en_v1_JAS.md"', 'SRC = STAGE3 / "Manuscript_en_v1_1_JAS.md"'),
    ('DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_JAS.docx"', 'DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_1_JAS.docx"'),
    ('PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_JAS.pdf"', 'PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_1_JAS.pdf"'),
    ('META = HERE / "gate_a_proof_korea_v1_meta.json"', 'META = HERE / "gate_a_proof_korea_v1_1_meta.json"'),
    ('SRC_SHA = "40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea"',
     'SRC_SHA = "aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82"'),
    ('"Manuscript_en_v1_JAS.md unchanged (40fafacb...)"', '"Manuscript_en_v1_1_JAS.md unchanged (aea4b9f6...)"'),
    ('chk("PDF_pages", "PDF has 36 pages", npages == 36, npages)', 'chk("PDF_pages", "PDF has 31 pages", npages == 31, npages)'),
    ('chk("LN_count", "line numbers 2..733 continuous (732 numbers)",\n    line_nums_sorted == list(range(2, 734)),',
     'chk("LN_count", "line numbers 2..614 continuous (613 numbers)",\n    line_nums_sorted == list(range(2, 615)),'),
    ('chk("FOOTER_each_page", "footer \'Page X of 36\' appears exactly once on each page", footer_ok)',
     'chk("FOOTER_each_page", "footer \'Page X of 31\' appears exactly once on each page", footer_ok)'),
    ('chk("IMG_pages", "each figure on its own page (34, 35, 36)", img_pages == [34, 35, 36], img_pages)',
     'chk("IMG_pages", "each figure on its own page (29, 30, 31)", img_pages == [29, 30, 31], img_pages)'),
    ('chk("PAGE_structure", "page breakdown recorded (body p1-p25, refs p26-29, tables p30-33, figures p34-36)",\n    page_of_concl == 25 and page_of_decl == 25 and page_of_refs == 26\n    and page_of_tables == 30 and page_of_figleg == 34, page_breakdown)',
     'chk("PAGE_structure", "page breakdown recorded (body p1-p20, refs p21-24, tables p25-28, figures p29-31)",\n    page_of_concl == 20 and page_of_decl == 20 and page_of_refs == 21\n    and page_of_tables == 25 and page_of_figleg == 29, page_breakdown)'),
    ('chk("PAGE_limit_measure", "20-page measurement recorded (double-spaced main text 25 pages; exceeds guidance)",\n    page_breakdown["main_text_pages_incl_abstract_and_conclusions"] == 25\n    and page_breakdown["meets_20_page_guidance_double_spaced"] is False, page_breakdown)',
     'chk("PAGE_limit_measure", "20-page guidance met (double-spaced main text p1-p20 incl abstract and conclusions)",\n    page_breakdown["main_text_pages_incl_abstract_and_conclusions"] == 20\n    and page_breakdown["meets_20_page_guidance_double_spaced"] is True, page_breakdown)'),
    ('(HERE / "verify_gate_a_proof_korea_v1_JAS_result.json")', '(HERE / "verify_gate_a_proof_korea_v1_1_JAS_result.json")'),
]
for a,b in reps:
    assert a in t, a[:60]
    t = t.replace(a,b)
out = src.parent / "verify_gate_a_proof_korea_v1_1_JAS.py"
out.write_text(t, encoding="utf-8")
print("verify script written", out.name)

rsrc = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\render_gate_a_pages_korea_v1_JAS.py")
r = rsrc.read_text(encoding="utf-8")
r = r.replace("Korea JAS v1 Gate A proof", "Korea JAS v1.1 Gate A proof")
r = r.replace("GateA_proof_Manuscript_en_v1_JAS.pdf", "GateA_proof_Manuscript_en_v1_1_JAS.pdf")
r = r.replace("gate_a_pages_korea_v1_JAS", "gate_a_pages_korea_v1_1_JAS")
rout = rsrc.parent / "render_gate_a_pages_korea_v1_1_JAS.py"
rout.write_text(r, encoding="utf-8")
print("render script written", rout.name)
