from pathlib import Path
src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_gate_a_proof_korea_v1_JAS.py")
t = src.read_text(encoding="utf-8")
reps = [
    ("Manuscript_en_v1_JAS.md", "Manuscript_en_v1_1_JAS.md"),
    ("GateA_proof_Manuscript_en_v1_JAS", "GateA_proof_Manuscript_en_v1_1_JAS"),
    ("gate_a_proof_korea_v1_meta.json", "gate_a_proof_korea_v1_1_meta.json"),
    ("GateA proof Manuscript_en_v1_JAS (R-07)", "GateA proof Manuscript_en_v1_1_JAS (R-07)"),
    ("Journal of Applied Statistics manuscript v1 Gate A proof", "Journal of Applied Statistics manuscript v1.1 Gate A proof"),
    ("Korea JAS v1 Gate A proof", "Korea JAS v1.1 Gate A proof"),
    ("(R-07, U11)", "(R-07, U12)"),
]
for a, b in reps:
    t = t.replace(a, b)
out = src.parent / "build_gate_a_proof_korea_v1_1_JAS.py"
out.write_text(t, encoding="utf-8")
print("written", out.name, len(t))
