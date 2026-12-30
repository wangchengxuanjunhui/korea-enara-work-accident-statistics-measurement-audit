from pathlib import Path
S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
# 1) upgrade summary: add gate results paragraph
p = S3 / "upgrade_U12_v1_1_compression_JAS.md"
t = p.read_text(encoding="utf-8")
old = "- 同步更新 `论证链自检.md` 与 `AI使用记录.md`，两件与新记录均过 writing_check、gate_text 与 writing-gate。"
new = (old + "\n- 主稿 v1.1 与 STROBE v1.1 与补充表 v1.1 均 writing_check 通过、gate_text FAIL 0 与 WARN 0。"
       "writing-gate 主稿 PASS（无阻断无警告），STROBE 与补充表 PASS_WITH_WARN（仅 AI 率 60.7 与 65.3 偏高，警告阈值 60，非阻断）。"
       "check_correspondence_email PASS，paper_quality_gate PASS（创新性 40/40、学术性 30/30、论文质量 30/30，总分 100/100）。")
assert old in t
t = t.replace(old, new)
p.write_text(t, encoding="utf-8", newline="\n")

# 2) progress + pool lines add gate results sentence
extra = ("另过主稿与 STROBE v1.1 与补充表 v1.1 三门禁（writing_check 通过、gate_text FAIL 0 与 WARN 0，"
         "writing-gate 主稿 PASS，STROBE 与补充表 PASS_WITH_WARN AI 率 60.7 与 65.3 非阻断），"
         "check_correspondence_email PASS，paper_quality_gate PASS 100/100。")
for fname in ["退稿处理任务池.md", "退稿处理车道进度.md"]:
    fp = ROOT / fname
    s = fp.read_text(encoding="utf-8")
    needle = "三件新文档与更新后的 论证链自检.md 与 AI使用记录.md 均 writing_check 通过、gate_text FAIL 0 与 WARN 0，"
    assert needle in s
    s = s.replace(needle, "三件新文档与更新后的 论证链自检.md 与 AI使用记录.md 均 writing_check 通过、gate_text FAIL 0 与 WARN 0，" + extra, 1)
    fp.write_text(s, encoding="utf-8", newline="\n")
print("updated")
