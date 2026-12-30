from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\check_numbers_en_v1_1_JAS.py")
s = p.read_text(encoding="utf-8")
reps = [
    ('"median admissible bound of 1.471"', '"median admissible bound 1.471"'),
    ('"maximum of 2.647"', '"maximum 2.647"'),
    ('"0.094 percentage points"', '"admissible bound of 0.094"'),
    ('"falls from 11 at 0.04 to one from 0.05 upward"', '"Tolerance grids (0.04 to 0.50) and the interval-overlap rule flag the same cell (R5)"'),
    ('"2,200 deaths and an accident fatality rate of 0.97 per 10,000"', '"On 25 May 2011 the Ministry revised the death definition"'),
    ('"1,931 deaths and 0.78"', '"giving 2,701 deaths from 2003"'),
    ('"about 2,432"', '"gives 2,432"'),
]
for a,b in reps:
    assert a in s, a
    s = s.replace(a,b)
p.write_text(s, encoding="utf-8")
print("ok")
