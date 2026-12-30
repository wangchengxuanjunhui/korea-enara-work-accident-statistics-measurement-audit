# -*- coding: utf-8 -*-
import io, re, sys
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\Manuscript_en_v1_JAS.md")
t = p.read_text(encoding="utf-8")
secs = re.split(r"(?m)^(?=## )", t)
for s in secs:
    first = s.splitlines()[0].strip() if s.strip() else ""
    print(len(s.split()), first)
subs = re.split(r"(?m)^(?=### )", t)
print("--- subsections ---")
for s in subs:
    first = s.splitlines()[0].strip() if s.strip() else ""
    if first.startswith("###"):
        print(len(s.split()), first)
