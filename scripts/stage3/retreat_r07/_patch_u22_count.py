# -*- coding: utf-8 -*-
from pathlib import Path

PIPE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
old = "终检脚本 verify_r07_step3_u22_20261231.py 全部断言 0 失败 PASS"
new = "终检脚本 verify_r07_step3_u22_20261231.py 199 项断言 0 失败 PASS"
for name in ["退稿处理车道进度.md", "退稿处理任务池.md"]:
    p = PIPE / name
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (name, t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
    print(name, p.stat().st_size, "replaced")
