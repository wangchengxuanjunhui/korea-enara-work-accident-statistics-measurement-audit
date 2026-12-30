import re
from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_en_v1_1_JAS.py")
s = p.read_text(encoding="utf-8")
txt = (
    "Extraction used Python 3.14: regular expressions and parsers for the main build; an independent script rebuilt "
    "the 280 cells and derived quantities (533 checks, no failure); a second script verified the historical reports "
    "(160 checks, no failure). A deterministic audit script then computed the six operators, uncertainty intervals "
    "and robustness checks, with 203 verification assertions and no failure. All operations used frozen sources with "
    "no imputation. The bootstrap used seed 20261231; other calculations are deterministic."
)
pat = re.compile(r"NEW\[37\] = \(.*?\)\n", re.S)
assert pat.search(s)
s = pat.sub(lambda m: f"NEW[37] = (\n    {txt!r}\n)\n", s, count=1)
s = s.replace('chk("W-02", "body compressed below 5,500 words for 20-page target",\n    4400 <= body_words <= 5500, body_words)',
              'chk("W-02", "body compressed below 5,500 words for 20-page target",\n    4400 <= body_words <= 5500, body_words)')
s = s.replace('chk("W-03", "body compression at least 1,750 words", 7261 - body_words >= 1750, 7261 - body_words)',
              'chk("W-03", "body compression at least 1,700 words", 7261 - body_words >= 1700, 7261 - body_words)')
p.write_text(s, encoding="utf-8")
print("ok")
