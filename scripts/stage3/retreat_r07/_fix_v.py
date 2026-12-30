from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\verify_r07_step3_u12_20261231.py")
s = p.read_text(encoding="utf-8")
s = s.replace('"题名至 5. Conclusions 为 p1 至 p20" in arg', '"题名至 Conclusions 为 p1 至 p20" in arg')
p.write_text(s, encoding="utf-8")
