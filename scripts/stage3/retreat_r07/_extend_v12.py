from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\verify_r07_step3_u12_20261231.py")
s = p.read_text(encoding="utf-8")
anchor = 'chk("V-31", "R-07 still marked unfinished in task pool", "R-07" in pool and "R-07 保持未完成" in pool)'
add = anchor + '''
chk("V-32", "v1.1 manuscript and companions writing_check pass, gate_text FAIL 0/WARN 0, writing-gate manuscript PASS and companions PASS_WITH_WARN",
    all("结论: 通过" in log_text("writing_check", t) for t in ["manuscript_v1_1", "STROBE_v1_1", "Supp_v1_1"])
    and all("FAIL 0 / WARN 0" in log_text("gate_text", t) for t in ["manuscript_v1_1", "STROBE_v1_1", "Supp_v1_1"])
    and "判定: **PASS**" in log_text("writing_gate", "manuscript_v1_1")
    and all("判定: **PASS_WITH_WARN**" in log_text("writing_gate", t) for t in ["STROBE_v1_1", "Supp_v1_1"]))
chk("V-33", "check_correspondence_email PASS and paper_quality_gate PASS 100/100 logged",
    "[PASS]" in log_text("check_correspondence_email", "check_correspondence_email")
    and "总分：100/100" in log_text("paper_quality_gate", "paper_quality_gate")
    and "结论：PASS" in log_text("paper_quality_gate", "paper_quality_gate"))
chk("V-34", "U12 summary includes paper_quality_gate PASS 100/100 and correspondence PASS",
    "paper_quality_gate PASS" in summ and "100/100" in summ and "check_correspondence_email PASS" in summ)'''
# note log_text for quality/corr uses tag == filename; our log_text builds U12_{tool}_{tag}.txt so pass tool names as tag
assert anchor in s
s = s.replace(anchor, add)
# fix tags for corr/quality: files are U12_check_correspondence_email.txt and U12_paper_quality_gate.txt
s = s.replace('log_text("check_correspondence_email", "check_correspondence_email")', 'read(LOGS / "U12_check_correspondence_email.txt")')
s = s.replace('log_text("paper_quality_gate", "paper_quality_gate")', 'read(LOGS / "U12_paper_quality_gate.txt")')
p.write_text(s, encoding="utf-8")
print("ok")
