import re
from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\check_numbers_en_v1_JAS.py")
t = p.read_text(encoding="utf-8")
for m in re.finditer(r'chk\("([^"]+)",\s*"([^"]+)"', t):
    print(m.group(1), "|", m.group(2))
