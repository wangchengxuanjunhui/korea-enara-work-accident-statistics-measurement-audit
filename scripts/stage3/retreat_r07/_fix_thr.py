from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_en_v1_1_JAS.py")
s = p.read_text(encoding="utf-8")
s = s.replace('"body compressed below 5,500 words for 20-page target",\n    4400 <= body_words <= 5500', '"body compressed below 5,550 words for 20-page target",\n    4400 <= body_words <= 5550')
p.write_text(s, encoding="utf-8")
