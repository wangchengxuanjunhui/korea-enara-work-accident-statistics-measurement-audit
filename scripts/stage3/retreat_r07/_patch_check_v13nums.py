# -*- coding: utf-8 -*-
import pathlib

r = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07")
p = r / "check_numbers_en_v1_3_JAS.py"
s = p.read_text(encoding="utf-8")

reps = [
    ('chk("S-02", "manuscript 54,620 bytes", len(raw) == 54620, len(raw))',
     'chk("S-02", "manuscript 54,934 bytes", len(raw) == 54934, len(raw))'),
    ('"132 agreed within 0.2 percentage points (R5 flags the same cell from 0.05 to 0.50)"',
     '"132 agreed within 0.2 percentage points (R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)"'),
    ('"maximum 2.647",\n                          "around 0.39 per 10,000"',
     '"maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)"'),
    ('"two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133"',
     '"two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133"'),
    ('"0.92% to 1.02% as 10.87%"',
     '"the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%"'),
]
for old, new in reps:
    assert s.count(old) == 1, (old[:60], s.count(old))
    s = s.replace(old, new)

marker = "# =====================================================================\n# Save\n"
assert s.count(marker) == 1
v13 = '''# =====================================================================
# V. v1.3 revision tokens and recomputations (gate B v1.2 P1-1 and accepted P2)
# =====================================================================
v13_tokens = [
    "checks R1 to R4 were pre-specified; checks R5 to R9 were pre-specified in this audit plan and extend an earlier version, as do the six operators and external benchmarks",
    "c_hat_t the change recomputed from levels and rounded to two decimals",
    "(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",
    "maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)",
    "the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%",
    "The 2025 annual report footnote states that platform workers",
    "The 2025 annual report footnote states platform workers",
    "a log decomposition from unrounded components attributes 0.65",
    "treat the 2003 death cell as pending official explanation",
    "42.11 percentage points (unrounded values) over 1999 to 2025 and accounts for the 23.21 percentage point difference",
    "the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000 (Supplementary Table S1)",
    "which the 2025 annual report footnote does not quantify",
]
for i, tok in enumerate(v13_tokens):
    chk(f"V13-T-{i:02d}", "v1.3 token present: " + tok, T(tok))

v13_absent = [
    "checks R1 to R9 were pre-specified",
    "around 0.39 per 10,000",
    "reproduces 0.92% to 1.02% as 10.87%",
    "the 2003 under-300 change of 10.9%",
    "(deaths) and -22.45% (accident fatality rate)",
    "explains the 23.21 percentage point difference",
    "The platform-worker note appears only in the 2025 and 2026 quarterly reports",
    "treat the cell as a break pending official explanation",
]
for i, tok in enumerate(v13_absent):
    chk(f"V13-A-{i:02d}", "v1.2 old token absent: " + tok, not T(tok))

# P1-1: admissible bound under two decimal precision conventions for c_hat_t
sep_flag = flag["sep"]
rec_rounded = float(flag["rec"])
rec_exact = 100.0 * (levels["DEATHS"][2003] / levels["DEATHS"][2002] - 1.0)
bound_rounded = 0.05 + max(abs(rec_rounded - flag["lo"]), abs(flag["hi"] - rec_rounded))
bound_exact = 0.05 + max(abs(rec_exact - flag["lo"]), abs(flag["hi"] - rec_exact))
chk("V13-R1", "rounded c_hat 3.69 gives bound 0.0939 and 75.9 times; exact 3.6852 gives 0.0891 and 80.0 times",
    round(rec_rounded, 2) == 3.69 and round(rec_exact, 4) == 3.6852
    and round(bound_rounded, 4) == 0.0939 and round(sep_flag / bound_rounded, 1) == 75.9
    and round(bound_exact, 4) == 0.0891 and round(sep_flag / bound_exact, 1) == 80.0
    and sep_flag > 70 * max(bound_rounded, bound_exact),
    (round(rec_exact, 4), round(bound_rounded, 5), round(bound_exact, 5)))

# P2: 2001 and 2002 accident fatality rate levels give -22.45%
fr01, fr02 = levels["FATAL_RATE_10K"][2001], levels["FATAL_RATE_10K"][2002]
chk("V13-R2", "2001 rate 1.47 to 2002 rate 1.14 gives -22.45%",
    (fr01, fr02) == (1.47, 1.14) and round((fr02 / fr01 - 1) * 100, 2) == -22.45,
    (fr01, fr02, round((fr02 / fr01 - 1) * 100, 4)))

# P2: maximum rate-cell admissible bound is the 2024 accident fatality rate change
rate_bounds = [(c["bound"], c["series"], c["year"]) for c in rc]
max_b = max(rate_bounds)
chk("V13-R3", "max rate-cell admissible bound 2.647 belongs to FATAL_RATE_10K 2024 with 0.39 to 0.39",
    max_b[1] == "FATAL_RATE_10K" and max_b[2] == 2024 and round(max_b[0], 3) == 2.647
    and (levels["FATAL_RATE_10K"][2023], levels["FATAL_RATE_10K"][2024]) == (0.39, 0.39),
    (round(max_b[0], 4), max_b[1], max_b[2]))

# P2: R5 tolerance grid at 0.04 flags ten further cells beyond the single 2003 flag
chk("V13-R4", "R5 at 0.04 has 11 discordant = 1 flag + 10 further",
    disc_count(0.04) == 11 and disc_count(0.04) - 1 == 10,
    disc_count(0.04))

# P2: 2003 under-300 levels 0.92% to 1.02% give +10.87%
u02, u03 = levels["LT300_RATE"][2002], levels["LT300_RATE"][2003]
chk("V13-R5", "2003 under-300 levels 0.92% to 1.02% give +10.87%",
    (u02, u03) == (0.92, 1.02) and round((u03 / u02 - 1) * 100, 2) == 10.87,
    (u02, u03, round((u03 / u02 - 1) * 100, 4)))

# Frozen v1.2 manuscript unchanged
V12 = S3 / "Manuscript_en_v1_2_JAS.md"
chk("V13-F1", "v1.2 manuscript frozen 54,620 bytes sha 1daebc32",
    V12.stat().st_size == 54620
    and sha(V12) == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6")

# Abstract 182 words, 319 lines, 20 refs, 4 tables, 3 figures unchanged
chk("V13-F2", "abstract 182 words and 319 lines unchanged",
    len(ab.split()) == 182 and len(lines) == 319)
v12_lines = V12.read_text(encoding="utf-8").splitlines()
changed = [i + 1 for i, (a_, b_) in enumerate(zip(v12_lines, lines)) if a_ != b_]
chk("V13-F3", "v1.3 vs v1.2 differs only on the 11 revised lines",
    changed == [27, 43, 81, 85, 109, 125, 153, 157, 163, 264, 293]
    and len(v12_lines) == len(lines) == 319, changed)
chk("V13-F4", "abstract identical between v1.2 and v1.3",
    re.search(r"^## Abstract\\n(.*?)^Keywords:", V12.read_text(encoding="utf-8"), re.S | re.M).group(1)
    == m_ab.group(1))
chk("V13-F5", "causal token count 5 unchanged and no new causal verbs",
    text.lower().count("causal") == 5)

'''
s = s.replace(marker, v13 + marker)
p.write_text(s, encoding="utf-8")
print("patched", p.stat().st_size)
