from pathlib import Path
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
SRC = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
# check_numbers frozen STROBE entry
p = SRC / "check_numbers_en_v1_1_JAS.py"
s = p.read_text(encoding="utf-8")
old = '("STROBE v1.1", STROBE, 15528, "ec799bb81cfec7f08da56be079b1a6c2fca879fc1d40a8e6f07eb6cfe1ac8cd6"),'
new = '("STROBE v1.1", STROBE, 15530, "a522d2ea8ec992ed0c0d5d552fd048607516cf635f707a93809a6496e7210a3a"),'
assert old in s
s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
# summary record
p = S3 / "upgrade_U12_v1_1_compression_JAS.md"
s = p.read_text(encoding="utf-8")
assert "15,528 字节、SHA-256 `ec799bb8…`" in s
s = s.replace("15,528 字节、SHA-256 `ec799bb8…`", "15,530 字节、SHA-256 `a522d2ea…`")
p.write_text(s, encoding="utf-8", newline="\n")
# progress and pool
for fname in ["退稿处理任务池.md", "退稿处理车道进度.md"]:
    p = ROOT / fname
    s = p.read_text(encoding="utf-8")
    assert "STROBE_checklist_en_v1_1_JAS.md 15,528 字节 SHA-256 ec799bb8…" in s
    s = s.replace("STROBE_checklist_en_v1_1_JAS.md 15,528 字节 SHA-256 ec799bb8…", "STROBE_checklist_en_v1_1_JAS.md 15,530 字节 SHA-256 a522d2ea…")
    p.write_text(s, encoding="utf-8", newline="\n")
# verify script
p = SRC / "verify_r07_step3_u12_20261231.py"
s = p.read_text(encoding="utf-8")
old = 'STROBE.stat().st_size == 15528 and sha(STROBE).startswith("ec799bb81cfec7f0")'
new = 'STROBE.stat().st_size == 15530 and sha(STROBE).startswith("a522d2ea8ec992ed")'
assert old in s
s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
print("updated all")
