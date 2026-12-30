# -*- coding: utf-8 -*-
import os
import io
ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
POOL = os.path.join(ROOT, "退稿处理任务池.md")
lines = open(POOL, encoding="utf-8").read().split("\n")
print("POOL lines", len(lines))
for i, ln in enumerate(lines):
    if ln.startswith("- [ ] R-07") or ln.startswith("- [ ] R-01"):
        print("IDX", i + 1, ln[:120])
# show last 6 lines
for i, ln in enumerate(lines[-8:]):
    print("TAIL", len(lines) - 8 + i + 1, ln[:200])
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
pl = open(PROG, encoding="utf-8").read().split("\n")
print("PROG lines", len(pl), "blank tail?", repr(pl[-1][:40]))
print("PROG last", pl[-2][:120] if len(pl) > 1 else "")
