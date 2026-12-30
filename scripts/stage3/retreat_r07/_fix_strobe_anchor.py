from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_u12_strobe_supp_v1_1_JAS.py")
s = p.read_text(encoding="utf-8")
s = s.replace('L_IN3 = one("That use assumes the series measures")', 'L_IN3 = one("That use assumes a stable construct")')
p.write_text(s, encoding="utf-8")
print("ok")
