# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
R07 = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
files = [S3 / "论证链自检.md", S3 / "AI使用记录.md", ROOT / "退稿处理车道进度.md", ROOT / "退稿处理任务池.md"]
repl = [
    ("8065 字节、SHA-256 c1a0dd5b…", "8056 字节、SHA-256 1af36e13…"),
    ("3116 字节、SHA-256 871b6636…", "3107 字节、SHA-256 a8de7251…"),
    ("（8065 字节", "（8056 字节"),
    ("（3116 字节", "（3107 字节"),
]
for p in files:
    s = p.read_text(encoding="utf-8")
    n = 0
    for a, b in repl:
        if a in s:
            n += s.count(a)
            s = s.replace(a, b)
    p.write_text(s, encoding="utf-8", newline="\n")
    print(p.name, "replacements", n)
