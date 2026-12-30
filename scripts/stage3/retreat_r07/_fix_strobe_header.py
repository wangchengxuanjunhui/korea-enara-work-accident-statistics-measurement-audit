from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_u12_strobe_supp_v1_1_JAS.py")
s = p.read_text(encoding="utf-8")
old = "Section and line (Manuscript_en_v1_JAS.md)"
assert old in s
s = s.replace(old, "Section and line (Manuscript_en_v1_1_JAS.md)")
p.write_text(s, encoding="utf-8")
print("builder fixed")
