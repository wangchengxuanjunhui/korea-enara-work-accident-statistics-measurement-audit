import re
from pathlib import Path
p=Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\Manuscript_en_v1_1_JAS.md")
t=p.read_text(encoding="utf-8")
for s in re.split(r"(?m)^(?=## )", t):
    print(len(s.split()), s.splitlines()[0][:50])
print("---")
for s in re.split(r"(?m)^(?=### )", t):
    h=s.splitlines()[0].strip()
    if h.startswith("###") and not h.startswith("### Table"):
        print(len(s.split()), h[:55])
