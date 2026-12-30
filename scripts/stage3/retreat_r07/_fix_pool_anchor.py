from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\update_u12_progress.py")
s = p.read_text(encoding="utf-8")
s = s.replace('l.startswith("  - 2026-12-31 03:48 新版手册已读（2026-12-30），已完成第③步 U11")', 'l.startswith("- 2026-12-31 03:48 新版手册已读（2026-12-30），已完成第③步 U11")')
p.write_text(s, encoding="utf-8")
