from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\check_numbers_en_v1_1_JAS.py")
s = p.read_text(encoding="utf-8")
reps = [
    ('"+1.63% over the full period"', '"+1.63% overall"'),
    ('"18.91% of all victims in 2024"', '"18.91% of victims in 2024"'),
    ('"from 2002 to 2025 the rate fell 15.58%"', '"2002-2025 fell 15.58%"'),
    ('"from 2011 to 2025 the change was 0.00%"', '"2011-2025 changed 0.00%"'),
    ('"annualised rate change of -1.24%, against -1.21%"', '"gave -1.24% annualised against -1.21%"'),
    ('"between 2019 and 2022 the rate rose 12.07%"', '"2019-2022 rose 12.07%"'),
    ('"27 start years ending in 2025"', '"27 start years ending 2025"'),
    ('"-27.78% (start 2003) to +35.42% (start 2017)"', '"from -27.78% (2003) to +35.42% (2017)"'),
    ('"median of -2.99%"', '"median -2.99%"'),
    ('"start years 2012 to 2021"', '"positive for 2012-2021"'),
    ('"seven start years after the 2018 break, four windows were positive, one zero and two negative"', '"among seven post-2018 starts, four positive, one zero, two negative"'),
    ('"-1.41% for 1998-2013"', '"-1.41% (1998-2013)"'),
    ('"-4.33% for 2003-2017"', '"-4.33% (2003-2017)"'),
    ('"+1.19% for 2011-2025"', '"+1.19% (2011-2025)"'),
    ('"+3.17% for 2014-2025"', '"+3.17% (2014-2025)"'),
    ('"+3.82% for 2017-2025"', '"+3.82% (2017-2025)"'),
    ('"21,420,560 in 2024 (+1,333,876, +6.23%)"', '"21,420,560 (+1,333,876, +6.23%)"'),
    ('"0.67% in 2024 to 0.65% in 2025"', '"from 0.67% to 0.65%"'),
    ('"3.05% above the precise 2024 rate and 2.52% above the printed 0.67%"', '"3.05% above the precise 2024 rate and 2.52% above printed 0.67%"'),
    ('"a growth of 3.05% rather than the observed 6.23%"', '"a growth of 3.05% rather than 6.23%"'),
    ('"151,661, or 3.08% above the observed 147,130"', '"151,661, 3.08% above 147,130"'),
    ('"18,874 victims among 4,299,837 insured workers in 2025 (0.4389%)"', '"18,874 victims among 4,299,837 insured (0.4389%)"'),
    ('"19,117 among 3,831,814 in 2024 (0.4989%), a change of -12.02%"', '"19,117 among 3,831,814 (0.4989%), a change of -12.02%"'),
]
miss=[]
for a,b in reps:
    if a not in s: miss.append(a[:70])
    s = s.replace(a,b)
if miss:
    print("MISSING:")
    for m in miss: print(" -", m)
p.write_text(s, encoding="utf-8")
print("done")
