# -*- coding: utf-8 -*-
"""Build Manuscript_en_v1_3_JAS.md from Manuscript_en_v1_2_JAS.md (R-07, Gate B v1.2 -> v1.3 minor revision).

v1.3 implements the Gate B v1.2 adjudicated P1-1 (c_hat_t rounding precision wording)
and the accepted P2 wording clarifications (items 1, 2, 3, 6, 8, 9, 10, 12, 13, 14 and
the optional from-unrounded-components wording of item 15). All edits are inline
wording clarifications: no number, interval, definition, assumption, claim strength,
table, figure, reference or line count is changed. The 319-line structure and the
U5 locked self-citation blocks / U4 prewritten clauses are preserved.
"""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
STAGE3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
HERE = Path(__file__).resolve().parent
SRC = STAGE3 / "Manuscript_en_v1_2_JAS.md"
OUT = STAGE3 / "Manuscript_en_v1_3_JAS.md"
META = HERE / "build_en_v1_3_JAS_meta.json"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


src_text = SRC.read_text(encoding="utf-8")
lines = src_text.splitlines()
chk("B-00", "v1.2 source frozen (319 lines, 54,620 bytes, sha 1daebc32)",
    len(lines) == 319 and SRC.stat().st_size == 54620
    and sha(SRC).startswith("1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6"))

work = list(lines)


def rep_line(ln, old_s, new_s, tag):
    cur = work[ln - 1]
    n = cur.count(old_s)
    chk(f"E-{tag}", f"line {ln} edit '{old_s[:48]}' occurs once", n == 1, n)
    if n == 1:
        work[ln - 1] = cur.replace(old_s, new_s)


# P1-1: define c_hat_t rounding precision (two-decimal recomputed change)
rep_line(43, "c_hat_t the change recomputed from levels; a separation above B_t is incompatible",
         "c_hat_t the change recomputed from levels and rounded to two decimals; a separation above B_t is incompatible",
         "P1-1-c_hat")

# P2-1: R5 tolerance grid clarification (0.05 to 0.50 flags only the 2003 death cell; 0.04 adds ten cells)
rep_line(81, "(R5 flags the same cell from 0.05 to 0.50)",
         "(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",
         "P2-1-r5-grid")

# P2-8: describe the two 2002 blanks as change cells
rep_line(81, "The two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133.",
         "The two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133.",
         "P2-8-blank-cells")

# P2-12: identify the cell for maximum admissible bound 2.647
rep_line(81, "with median admissible bound 1.471 and maximum 2.647 around 0.39 per 10,000.",
         "with median admissible bound 1.471 and maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000).",
         "P2-12-max-bound-cell")

# P2-13: restate the 2003 under-300 arithmetic as levels -> printed change
rep_line(85, "the 2003 under-300 change of 10.9% reproduces 0.92% to 1.02% as 10.87%.",
         "the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%.",
         "P2-13-under300")

# P2-2/P2-3: unify footnote attribution to the 2025 annual report
rep_line(109, "The 2025 report footnote states that platform workers may be counted on a net basis",
         "The 2025 annual report footnote states that platform workers may be counted on a net basis",
         "P2-2-footnote-109")
rep_line(153, "The 2025 report footnote states platform workers",
         "The 2025 annual report footnote states platform workers",
         "P2-2-footnote-153")
rep_line(293, "The 156,660 gap may reflect unallocated insured groups; it is not the number of platform workers, which the footnote does not quantify. The platform-worker note appears only in the 2025 and 2026 quarterly reports.",
         "The 156,660 gap may reflect unallocated insured groups; it is not the number of platform workers, which the 2025 annual report footnote does not quantify.",
         "P2-3-table3-note")

# P2-15: optional wording from unrounded components (no number changes)
rep_line(125, "a log decomposition attributes 0.65 of the 6.04 log percentage points",
         "a log decomposition from unrounded components attributes 0.65 of the 6.04 log percentage points",
         "P2-15-unrounded-components")

# P2-6: specify the 2003 death cell pending official explanation
rep_line(157, "treat the cell as a break pending official explanation, avoid short-term changes",
         "treat the 2003 death cell as pending official explanation, avoid short-term changes",
         "P2-6-break-cell")

# P2-4 and P2-9: accounts for (not explains) and unrounded qualifier on 42.11
rep_line(163, "and the LFS coverage ratio rises 42.11 percentage points over 1999 to 2025 and explains the 23.21 percentage point difference in long-run fatal-rate decline.",
         "and the LFS coverage ratio rises 42.11 percentage points (unrounded values) over 1999 to 2025 and accounts for the 23.21 percentage point difference in long-run fatal-rate decline.",
         "P2-4-9-accounts-unrounded")

# P2-14: distinguish R1-R4 pre-specified vs R5-R9 pre-specified in this audit plan and extending earlier version
rep_line(27, "starting-year windows and checks R1 to R9 were pre-specified. The six operators, external benchmarks and checks R5 to R9 extend an earlier version.",
         "starting-year windows and checks R1 to R4 were pre-specified; checks R5 to R9 were pre-specified in this audit plan and extend an earlier version, as do the six operators and external benchmarks.",
         "P2-14-audit-plan")

# P2-10 (partial): add the 2001 accident fatality rate level to Table 2 note; also use change labels
rep_line(264, "The two 2002 blank year-on-year cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), but are printed as blanks.",
         "The two 2002 blank year-on-year cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), but are printed as blanks; the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000 (Supplementary Table S1).",
         "P2-10-table2-note")

out_text = "\n".join(work) + "\n"

# ---------------------------------------------------------------- verification
chk("S-01", "line count unchanged at 319", len(work) == 319, len(work))

num_tokens = [
    "132 of 133", "7.126", "0.0939", "0.1178", "3.69%", "10.9%", "1.471", "2.647",
    "[3.646%, 3.724%]", "[10.85%, 10.95%]", "1.030531", "1.062271", "0.970121",
    "+3.0531%", "-5.8620%", "-2.9879%", "+3.0075", "-6.0409", "-3.0334", "-0.9914", "1.9914",
    "0.6869%", "22,597,776", "22,754,436", "156,660", "0.69%", "0.6885%", "1.0069325", "0.6511%", "-2.32%",
    "-10.17%", "-5.66%", "+12.50%", "+10.80%", "+13.86%", "-2.69%", "+9.45%",
    "0.9879", "0.3832", "2.577982", "1,376/872", "2.605", "2.5584", "2.6533",
    "2026-12-08", "16 September 2026", "2026-12-09",
    "27 comparison years", "Nineteen of the 27", "0.62 to 2.43", "3.86 and 3.83", "3.861 and 3.832",
    "0.0048", "36.67%", "69.08%", "74.65%", "78.79%", "42.11 percentage points", "4.14 percentage points",
    "6.04", "5.40", "21,559,241", "1,195,195", "0.4975%", "0.5094%", "2.39%", "4.76%",
    "2.882", "3.019", "79.82%", "56.61%", "23.21 percentage points",
    "[-4.44%, -1.50%]", "[-5.06%, 0.00%]", "22,074,560", "151,661", "3.08%", "0.65",
    "[-1.83%, -0.59%]", "[-2.12, -0.30]", "[-2.62, -1.08]", "[-6.57, -5.18]", "[-1.50, -0.10]", "[4.50, 9.54]",
    "[-6.57%, -5.18%]", "1.39 to 1.60", "-1.35% to -1.11%", "-27.78%", "+35.42%",
    "15 windows were negative", "two zero", "10 positive", "-1.41%", "-4.33%", "+1.19%", "+3.17%", "+3.82%",
    "-6.75%", "-3.51%", "0.993115", "1.16%", "3.66%", "6.26%", "-12.02%", "-0.30%", "-15.11%", "-1.14%",
    "[-11.76%, -8.55%]", "[-7.48%, -3.81%]", "[10.31%, 14.74%]", "5.38 percentage points", "5.54",
    "63.20 percentage points", "75.9 times", "1.47",
]
missing_tokens = [x for x in num_tokens if x not in out_text]
chk("N-01", "numeric token list retained (plus 1.47)", not missing_tokens, missing_tokens)

v13_required = [
    # P1-1
    "c_hat_t the change recomputed from levels and rounded to two decimals",
    # P2-1
    "(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",
    # P2-2/P2-3
    "The 2025 annual report footnote states that platform workers may be counted on a net basis",
    "The 2025 annual report footnote states platform workers may be counted on a net basis across establishments",
    "which the 2025 annual report footnote does not quantify",
    # P2-4/P2-9
    "42.11 percentage points (unrounded values) over 1999 to 2025 and accounts for the 23.21 percentage point difference",
    # P2-6
    "treat the 2003 death cell as pending official explanation",
    # P2-8
    "The two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133",
    "The two 2002 blank year-on-year cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change)",
    # P2-10
    "the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000 (Supplementary Table S1)",
    # P2-12
    "maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)",
    # P2-13
    "the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%",
    # P2-14
    "checks R1 to R4 were pre-specified; checks R5 to R9 were pre-specified in this audit plan and extend an earlier version, as do the six operators and external benchmarks",
    # P2-15
    "a log decomposition from unrounded components attributes 0.65 of the 6.04 log percentage points",
]
missing_req = [x for x in v13_required if x not in out_text]
chk("G-01", "all 14 Gate B v1.2 accepted P1/P2 strings present", not missing_req, missing_req)

v13_absent = [
    "c_hat_t the change recomputed from levels;",
    "R5 flags the same cell from 0.05 to 0.50)",
    "The 2025 report footnote",
    "which the footnote does not quantify",
    "The platform-worker note appears only in the 2025 and 2026 quarterly reports",
    "over 1999 to 2025 and explains the 23.21",
    "treat the cell as a break pending official explanation",
    "(deaths) and -22.45% (accident fatality rate), outside the 133",
    "-5.20% (deaths) and -22.45% (accident fatality rate), but are printed as blanks",
    "maximum 2.647 around 0.39 per 10,000",
    "the 2003 under-300 change of 10.9% reproduces 0.92% to 1.02% as 10.87%",
    "checks R1 to R9 were pre-specified",
    "a log decomposition attributes 0.65 of the 6.04",
]
found_absent = [x for x in v13_absent if x in out_text]
chk("G-02", "superseded v1.2 strings absent", not found_absent, found_absent)
chk("G-03", "no 'novel' wording and no overclaim tokens",
    "novel" not in out_text.lower()
    and all(x not in out_text.lower() for x in ["driven by", "reflects", "significant", "due to", "caused by", "led to", "resulted in"]))
chk("G-04", "no em dash, Chinese semicolon or placeholder",
    all(x not in out_text for x in ["—", "；", "——", "TODO", "待补"]))
chk("G-05", "causal wording count 5 and all boundary phrases retained",
    out_text.count("causal") == 5 and all(x in out_text for x in [
        "test causal effects", "do not identify causal effects", "not a causal effect of the rule",
        "no individual records, imputation or causal estimation", "does not infer motives or causal effects"]))

# locked blocks: U5 all verbatim; U4 abstract conclusion verbatim; U4 conclusions and
# implications unchanged since v1.2 (P1 B clauses already applied)
u4 = json.loads((STAGE3 / "upgrade_U4_claim_calibration_JAS.json").read_text(encoding="utf-8"))
u5 = json.loads((STAGE3 / "upgrade_U5_selfcitations_JAS.json").read_text(encoding="utf-8"))
u5_ins = u5["C_placement_and_draft_blocks"]["inserted_sentences"]
u5_missing = [k for k, s in u5_ins.items() if s not in out_text]
chk("L-01", "all 5 U5 locked blocks verbatim", not u5_missing, u5_missing)
chk("L-02", "U4 abstract conclusion sentence verbatim and final",
    u4["prewritten_paragraphs"]["abstract_conclusion"]["text"] in out_text and
    " ".join(out_text.split("## Abstract")[1].split("Keywords:")[0].split()).endswith(
        " ".join(u4["prewritten_paragraphs"]["abstract_conclusion"]["text"].split())))
exp_concl = u4["prewritten_paragraphs"]["conclusions"]["text"].replace(
    "that transfer to other official statistical series.",
    "that can be applied to other official statistical series under the stated conditions.")
exp_impl = u4["prewritten_paragraphs"]["implications"]["text"].replace(
    "The same operators transfer to other administrative series because each operator states",
    "The operators can be applied to other administrative series under the stated conditions because each operator states")
chk("L-03", "U4 conclusions differ only in the v1.2 P1 B clause",
    exp_concl in out_text and u4["prewritten_paragraphs"]["conclusions"]["text"] not in out_text)
chk("L-04", "U4 implications differ only in the v1.2 P1 B clause",
    exp_impl in out_text and u4["prewritten_paragraphs"]["implications"]["text"] not in out_text)

# word counts
m_i = re.search(r"^## 1\. Introduction", out_text, re.M)
m_d = re.search(r"^## Declarations", out_text, re.M)
body_words = len(out_text[m_i.start():m_d.start()].split())
t2c_words = len(out_text[:m_d.start()].split())
m_ab = re.search(r"^## Abstract\n(.*?)^Keywords:", out_text, re.S | re.M)
ab_words = len(" ".join(m_ab.group(1).split()).split())
chk("W-01", "abstract remains 182 words (<= 200)", ab_words == 182, ab_words)
chk("W-02", "body words modestly above v1.2 (<= 5,620 for 20-page budget)", 5522 <= body_words <= 5620, body_words)
chk("W-03", "title..Conclusions words <= 5,850 for 20-page budget", t2c_words <= 5850, t2c_words)
chk("W-04", "line count 319 unchanged", len(work) == 319, len(work))

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
OUT.write_text(out_text, encoding="utf-8")
meta = {
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "unit": "R-07 step 3 v1.3 JAS English manuscript minor revision (Gate B v1.2 P1-1 + accepted P2 wording)",
    "source": {"file": SRC.name, "bytes": SRC.stat().st_size, "lines": len(src_text.splitlines()),
               "sha256": sha(SRC)},
    "output": {"file": OUT.name, "bytes": OUT.stat().st_size, "lines": len(work),
               "chars_lf": len(out_text), "sha256": sha(OUT),
               "abstract_words": ab_words, "body_words": body_words,
               "title_to_conclusions_words": t2c_words},
    "edited_lines": [ln for ln in range(1, len(lines) + 1) if work[ln - 1] != lines[ln - 1]],
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(meta["output"], ensure_ascii=False))
print("status", meta["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
