from pathlib import Path
src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\check_en_v1_1_JAS.py")
t = src.read_text(encoding="utf-8")
reps = [
    ('"""Deterministic verification for R-07 step 3 U12: Manuscript_en_v1_1_JAS.md assembly (v1.1 compressed, 20-page target) (JAS standard)."""',
     '"""Deterministic verification for R-07 step 3 v1.2 revision: Manuscript_en_v1_2_JAS.md (Gate B v1.1 P1 A-D and accepted P2 applied) (JAS standard)."""'),
    ('MS = STAGE3 / "Manuscript_en_v1_1_JAS.md"', 'MS = STAGE3 / "Manuscript_en_v1_2_JAS.md"'),
    ('OUT = SRC / "check_en_v1_1_JAS_result.json"', 'OUT = SRC / "check_en_v1_2_JAS_result.json"'),
    ('for i, (nm, p, pref, sz) in enumerate(frozen):',
     'frozen.insert(0, ("v1.1", STAGE3 / "Manuscript_en_v1_1_JAS.md", "aea4b9f6dc2a56d5", 54407))\nfor i, (nm, p, pref, sz) in enumerate(frozen):'),
    ('chk("S-01", "manuscript exists, UTF-8, non-empty", len(raw) > 45000, len(raw))',
     'chk("S-01", "manuscript exists, UTF-8, non-empty", len(raw) > 45000, len(raw))\nchk("S-01b", "manuscript 54,620 bytes and 319 lines", len(raw) == 54620 and len(lines) == 319, (len(raw), len(lines)))'),
    ('chk("S-05", "unstructured abstract <= 200 words", ab_words <= 200 and "Objectives" not in ab_raw and "**" not in ab_raw, ab_words)',
     'chk("S-05", "unstructured abstract <= 200 words", ab_words <= 200 and "Objectives" not in ab_raw and "**" not in ab_raw, ab_words)\nchk("S-05b", "abstract 182 words", ab_words == 182, ab_words)'),
    ('chk("S-08", "body word count between 4,500 and 5,700 (v1.1 compressed for 20-page limit)", 4500 <= body_words <= 5700, body_words)',
     'chk("S-08", "body word count held at or below v1.1 level 5,522 (20-page limit)", 5000 <= body_words <= 5522, body_words)\n_chk_t2c = len(t[:t.index("## Declarations")].split())\nchk("S-08b", "title to Conclusions <= v1.1 5,736 words", _chk_t2c <= 5736, _chk_t2c)'),
    ('    "132 of 133", "7.126", "0.094", "3.69%", "10.9%", "0.1178", "1.471", "2.647",',
     '    "132 of 133", "7.126", "0.0939", "3.69%", "10.9%", "0.1178", "1.471", "2.647",'),
]
for a, b in reps:
    assert a in t, a[:60]
    t = t.replace(a, b)

# locked block section: replace U4 verbatim loop with v1.2 P1 B clause checks
old_lock = '''u4 = json.loads(read(STAGE3 / "upgrade_U4_claim_calibration_JAS.json"))
for k in ["conclusions", "implications", "abstract_conclusion"]:
    s = u4["prewritten_paragraphs"][k]["text"]
    chk("L-U4-" + k, f"U4 prewritten {k} verbatim ({u4['prewritten_paragraphs'][k]['words']} words)", s in t)'''
new_lock = '''u4 = json.loads(read(STAGE3 / "upgrade_U4_claim_calibration_JAS.json"))
u4_concl_old = u4["prewritten_paragraphs"]["conclusions"]["text"]
u4_impl_old = u4["prewritten_paragraphs"]["implications"]["text"]
u4_concl_new = u4_concl_old.replace("that transfer to other official statistical series.", "that can be applied to other official statistical series under the stated conditions.")
u4_impl_new = u4_impl_old.replace("The same operators transfer to other administrative series because each operator states", "The operators can be applied to other administrative series under the stated conditions because each operator states")
chk("L-U4-abstract_conclusion", "U4 prewritten abstract conclusion verbatim", u4["prewritten_paragraphs"]["abstract_conclusion"]["text"] in t)
chk("L-U4-conclusions", "U4 conclusions differ only in the P1 B transfer clause", u4_concl_new in t and u4_concl_old not in t)
chk("L-U4-implications", "U4 implications differ only in the P1 B transfer clause", u4_impl_new in t and u4_impl_old not in t)'''
assert old_lock in t
t = t.replace(old_lock, new_lock)

old_impl = '''chk("L-U4-impl", "Implications prewritten paragraph opens 4.4",
    u4["prewritten_paragraphs"]["implications"]["text"] in body.split("### 4.4")[1][:2000])'''
new_impl = '''chk("L-U4-impl", "Implications paragraph with P1 B clause opens 4.4",
    u4_impl_new in body.split("### 4.4")[1][:2200])'''
assert old_impl in t
t = t.replace(old_impl, new_impl)

# insert v1.2 Gate B checks before first appearance order
anchor = "# first appearance order in Introduction and Discussion"
add = '''# ---------- Gate B v1.1 -> v1.2 required changes ----------
v12_required = [
    "The admissible rounding bound is B_t = h/2 + max(|c_hat_t - inf(I_t)|, |sup(I_t) - c_hat_t|)",
    "0.0939 for the 2003 death cell; at most 0.1178 among the 52 consistent count cells",
    "75.9 times the admissible bound of 0.0939",
    "g = 156,660/22,754,436 = 0.6885%",
    "133 printed recomputable cells",
    "R5 flags the same cell from 0.05 to 0.50",
    "The two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133",
    "reference-group workers 21,420,560 and 22,754,436",
    "approximately the printed 10.9%",
    "(ILOSTAT, 2026) in 1999",
    "unrounded values",
    "The operators can be applied to other administrative series under the stated conditions because each operator states",
    "that can be applied to other official statistical series under the stated conditions",
    "descriptive trend bounds for temporal variation and serial dependence in a deterministic series; they are non-inferential",
    "### Table 4. Descriptive trend bounds for the five annual series, 1998-2025",
    "These descriptive trend bounds describe temporal variation and serial dependence in a deterministic published series and are non-inferential",
    "The HAC/OLS width ratio is 1.39 to 1.60 from unrounded endpoints",
    "not Cohen's kappa",
    "treat the cell as a break pending official explanation",
    "The 2003 death change remains unresolved",
    "not the number of platform workers",
    "The platform-worker note appears only in the 2025 and 2026 quarterly reports",
    "model API and local scripting environment",
    "formalises a measurement-audit framework with six operators",
    "six-operator measurement-audit protocol with explicit identities, rounding intervals and applicability conditions",
]
for i, s in enumerate(v12_required):
    chk(f"V12-REQ-{i:02d}", "v1.2 required string: " + s[:46], s in t)
v12_absent = [
    "admissible bound of 0.094", "maximum 0.05", "close to 10.9%", "hard break",
    "The same operators transfer", "that transfer to other official statistical series.",
    "22,754,436 and 21,420,560", "a transferable operator set", "transferable operator",
    "measurement audit with six operators", "statistical measurement-audit method",
    "Trend uncertainty for the five annual series",
    "may reflect platform workers or other unallocated insured groups",
    "The intervals describe temporal variation and serial dependence in a deterministic published series",
]
for i, s in enumerate(v12_absent):
    chk(f"V12-ABS-{i:02d}", "superseded v1.1 string absent: " + s[:46], s not in t)
chk("V12-01", "no 'novel' wording in manuscript", "novel" not in t.lower())
chk("V12-02", "P1 D labels in 2.6 and Table 4", all(x in t for x in [
    "descriptive trend bounds", "non-inferential", "Table 4. Descriptive trend bounds"]))
chk("V12-03", "P1 C positioning wording: framework/protocol, no methodological novelty claim",
    "formalises a measurement-audit framework with six operators" in t
    and "six-operator measurement-audit protocol" in t)
chk("V12-04", "P1 A admissible bound definition and two values in 2.4",
    "admissible rounding bound is B_t" in t and "0.0939 for the 2003 death cell" in t
    and "at most 0.1178 among the 52 consistent count cells" in t)
chk("V12-05", "kappa note not Cohen's kappa in Table 1 B row",
    "kappa = sign(s_t0) epsilon (not Cohen's kappa)" in t)
chk("V12-06", "P1 B claims removed and applicability conditions stated",
    "can be applied to other administrative series under the stated conditions" in t
    and "can be applied to other official statistical series under the stated conditions" in t)
chk("V12-07", "printed cell distinction and tolerance grid clarification",
    "133 printed recomputable cells" in t and "two were printed blanks" in t
    and "R5 flags the same cell from 0.05 to 0.50" in t and "maximum 0.05" not in t)
chk("V12-08", "2002 blanks outside 133 and printed in Table 2 note retained",
    "The two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133" in t)
chk("V12-09", "reference-worker order fixed 2024 then 2025", "workers 21,420,560 and 22,754,436" in t)
chk("V12-10", "11.06% labelled approximately", "approximately the printed 10.9%" in t and "close to 10.9%" not in t)
chk("V12-11", "ILOSTAT citation near LFS coverage sentence", "LFS employment (ILOSTAT, 2026) in 1999" in t)
chk("V12-12", "unrounded values noted for coverage and log decomposition", "(+42.11 percentage points; unrounded values)" in t)
chk("V12-13", "HAC/OLS ratio from unrounded endpoints in Table 4 note", "1.39 to 1.60 from unrounded endpoints" in t)
chk("V12-14", "AI disclosure adds service and purpose", "accessed through its model API and local scripting environment" in t)
chk("V12-15", "2003 break pending official explanation in 4.3 and unresolved in 4.5",
    "break pending official explanation" in t and "The 2003 death change remains unresolved." in t and "hard break" not in t)
chk("V12-16", "Table 3 note platform workers not equated with gap amount",
    "not the number of platform workers" in t and "appears only in the 2025 and 2026 quarterly reports" in t)
chk("V12-17", "abstract 156,660 repeated once",
    " ".join(re.search(r"^## Abstract\\n(.*?)^Keywords:", t, re.S | re.M).group(1).split()).count("156,660") == 1)

'''
assert anchor in t
t = t.replace(anchor, add + anchor)

t = t.replace('"unit": "R-07 step 3 U12 JAS English upgrade manuscript v1.1 assembly check"',
              '"unit": "R-07 step 3 v1.2 JAS English upgrade manuscript revision check"')
out = src.parent / "check_en_v1_2_JAS.py"
out.write_text(t, encoding="utf-8")
print("written", out.name, len(t))
