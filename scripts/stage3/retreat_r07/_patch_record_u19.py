# -*- coding: utf-8 -*-
import hashlib
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\公开仓库同步_JAS_v1.3_2026-12-31.md")
t = p.read_text(encoding="utf-8")
reps = [
    (
        "- 跟进提交 `a330ef99611ba48b05ba81a3cd243e1324d7a5fb`：再次刷新 `verify_repo_r07_jas_v1_3.py`（STROBE 版本串按 v1_3 与数字对账文档断言改为 0.0939 与 2.577982）与 `repo_manifest.json`，为最终头提交 `a330ef9961…`，blob 456 不变。",
        "- 跟进提交 `a330ef99611ba48b05ba81a3cd243e1324d7a5fb`：再次刷新 `verify_repo_r07_jas_v1_3.py`（STROBE 版本串按 v1_3 与数字对账文档断言改为 0.0939 与 2.577982）与 `repo_manifest.json`。\n- 跟进提交 `13699f7ac6fcd680757dec42d37b68b97945ae11`：刷新 `gates/Quality_gate_report.md`（U19 重跑 paper_quality_gate 时间 2026-12-31 05:11，仍 PASS 100/100）与 `repo_manifest.json`，为最终头提交 `13699f7a…`，blob 456 不变。",
    ),
    (
        "| gates/Quality_gate_report.md | 308 | paper_quality_gate PASS 100/100，SHA-256 7ac7e403… |",
        "| gates/Quality_gate_report.md | 308 | paper_quality_gate PASS 100/100（2026-12-31 05:11），SHA-256 88207f43… |",
    ),
    (
        "归档 23,252,344 字节，SHA-256 `9a6fe59a74cf1e817265ae7a66e4874620319faa61ef2f422f75cf0dd9d34c46`",
        "归档 23,252,349 字节，SHA-256 `e0a4adb2781ba8586533c56b3b61f80931f347577ddbbb72bdf34ab49a4a9cbb`",
    ),
    (
        "头提交 `a330ef99…` 与同步记录一致",
        "头提交 `13699f7a…` 与同步记录一致",
    ),
    (
        "- README_JAS_v1.3.md（9,997 字节）：writing_check 通过（8,360 字，引号 0，破折号 0，分号 0，省略号 0，AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 13.3 low，防御性命中 0，AI 腔命中 0）。日志在 `_src/round027_korea/stage3/retreat_r07/logs/`。",
        "- README_JAS_v1.3.md（9,997 字节）：writing_check 通过（8,360 字，引号 0，破折号 0，分号 0，省略号 0，AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 13.3 low，防御性命中 0，AI 腔命中 0）。paper_quality_gate 复核 PASS 100/100（2026-12-31 05:11，创新性 40 与学术性 30 与论文质量 30），check_correspondence_email PASS。日志在 `_src/round027_korea/stage3/retreat_r07/logs/`。",
    ),
]
for old, new in reps:
    assert old in t, old[:60]
    t = t.replace(old, new)
p.write_text(t, encoding="utf-8", newline="\n")
b = p.read_bytes()
print(len(b), hashlib.sha256(b).hexdigest())
