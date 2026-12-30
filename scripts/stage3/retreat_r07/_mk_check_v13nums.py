# -*- coding: utf-8 -*-
import pathlib

r = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07")
s = (r / "check_numbers_en_v1_2_JAS.py").read_text(encoding="utf-8")
s = s.replace("Manuscript_en_v1_2_JAS.md", "Manuscript_en_v1_3_JAS.md")
s = s.replace("check_numbers_en_v1_2_JAS_result.json", "check_numbers_en_v1_3_JAS_result.json")
s = s.replace("R-07 step 3 U13 JAS v1.2 numbers reconciliation", "R-07 step 3 JAS v1.3 numbers reconciliation")
s = s.replace(
    '("MS", MS, 54620, "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6")',
    '("MS", MS, 54934, "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")',
)
s = s.replace("Manuscript_en_v1_2_JAS.md (R-07 step 3 U12, v1.1 compressed JAS version)", "Manuscript_en_v1_3_JAS.md (R-07 step 3, v1.3 JAS version)")
out = r / "check_numbers_en_v1_3_JAS.py"
out.write_text(s, encoding="utf-8")
print("written", out.stat().st_size)
