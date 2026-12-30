# -*- coding: utf-8 -*-
import hashlib, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
REC = S3 / "公开仓库同步_JAS_v1.3_2026-12-31.md"
PROG = ROOT / "退稿处理车道进度.md"
POOL = ROOT / "退稿处理任务池.md"

t = REC.read_text(encoding="utf-8")
t = t.replace(
    "| gates/Quality_gate_report.md | 308 | paper_quality_gate PASS 100/100（2026-12-31 05:11），SHA-256 88207f43… |",
    "| gates/Quality_gate_report.md | 308 | paper_quality_gate PASS 100/100（2026-12-31 05:11），同步快照 SHA-256 88207f43…，该报告为门禁重跑覆盖生成的活文件 |",
)
t = t.replace(
    "两件 writing_check 通过、gate_text FAIL 0 与 WARN 0，writing-gate 论证链自检 PASS_WITH_WARN（AI 率 50.3 low，6 处警告非阻断）与 AI使用记录 PASS（AI 率 52.9 low）。历史轮次校验脚本冻结的哈希保留为当时快照，不回溯改写。",
    "两件 writing_check 通过，gate_text 论证链自检 FAIL 0 与 WARN 0，AI使用记录 FAIL 0 与 WARN 1（T6 命中 1 处为脱敏副本说明用词，属非阻断标记，按文件用途判为可交付），writing-gate 论证链自检 PASS_WITH_WARN（AI 率 50.3 low，6 处警告非阻断）与 AI使用记录 PASS（AI 率 52.9 low）。历史轮次校验脚本冻结的哈希保留为当时快照，不回溯改写。",
)
t = t.replace(
    "paper_quality_gate 复核 PASS 100/100（2026-12-31 05:11，创新性 40 与学术性 30 与论文质量 30），check_correspondence_email PASS。日志在 `_src/round027_korea/stage3/retreat_r07/logs/`。",
    "paper_quality_gate 复核 PASS 100/100（2026-12-31 05:11，创新性 40 与学术性 30 与论文质量 30），check_correspondence_email PASS，该报告为门禁重跑覆盖生成的活文件，仓库副本保留 05:11 同步快照。日志在 `_src/round027_korea/stage3/retreat_r07/logs/`。",
)
REC.write_text(t, encoding="utf-8", newline="\n")
b = REC.read_bytes()
new_sha = hashlib.sha256(b).hexdigest()
print("new record", len(b), new_sha)

# update progress and pool references (old record size/hash and AI gate_text wording)
for path in (PROG, POOL):
    s = path.read_text(encoding="utf-8")
    s = s.replace("公开仓库同步_JAS_v1.3_2026-12-31.md（10,217 字节、SHA-256 132082c9…）",
                  f"公开仓库同步_JAS_v1.3_2026-12-31.md（{len(b):,} 字节、SHA-256 {new_sha[:8]}…）")
    s = s.replace("两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 自检 PASS_WITH_WARN（AI 率 50.3 low，6 处警告非阻断）与 AI记录 PASS（AI 率 52.9 low）",
                  "两件 writing_check 通过，gate_text 论证链自检 FAIL 0 与 WARN 0，AI使用记录 FAIL 0 与 WARN 1（T6 命中 1 处为脱敏副本说明用词，属非阻断标记，按用途判为可交付），writing-gate 自检 PASS_WITH_WARN（AI 率 50.3 low，6 处警告非阻断）与 AI记录 PASS（AI 率 52.9 low）")
    s = s.replace("两件 writing_check 通过、gate_text FAIL 0 与 WARN 0。",
                  "两件 writing_check 通过，gate_text 论证链自检 FAIL 0 与 WARN 0，AI使用记录 FAIL 0 与 WARN 1（T6 命中 1 处为脱敏副本说明用词，按用途判为可交付）。")
    path.write_text(s, encoding="utf-8", newline="\n")
    print("updated", path.name)
