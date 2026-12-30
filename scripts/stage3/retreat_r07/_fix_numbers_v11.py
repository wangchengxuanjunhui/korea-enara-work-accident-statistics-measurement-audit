from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\check_numbers_en_v1_1_JAS.py")
s = p.read_text(encoding="utf-8")
reps = [
    ('"2024 both sums equalled the total of 21,420,560"', '"2024 both sums equalled 21,420,560"'),
    ('"147,130 and 142,771 victims; 2,248 and 2,098 deaths"', '"Victim and death sums closed exactly in both years (147,130 and 142,771; 2,248 and 2,098)"'),
    ('"2,102 victims, 377 deaths, 1,520 insured workers, 138.29%"', '"2,102 victims, 377 deaths, 1,520 insured, 138.29%"'),
    ('"other mining (4.61%, 342 victims among 7,411 insured; total mining 8,931 insured)"', '"other mining (4.61%, 342 of 7,411; total 8,931 insured)"'),
    ('"55,493 victims, 413 deaths", "0.42% in both years"', '"55,493 victims, 413 deaths", "0.42%"'),
    ('"1,107 deaths (49.24% of all deaths in 2025)"', '"Manufacturing and construction accounted for 1,107 deaths (49.24%)"'),
    ('"0.59% in 2013 to 0.53% in 2014"', '"0.59% to 0.53%"'),
    ('"19,073,438 insured workers against 18,560,142 in 2017 (+2.77%)"', '"Insured workers were 19,073,438 against 18,560,142 in 2017 (+2.77%)"'),
    ('"victim effect of +13.86% and a denominator effect of -2.69%"', '"victim effect +13.86% and denominator effect -2.69%"'),
    ('"[-11.76%, -8.55%], [-7.48%, -3.81%] and [10.31%, 14.74%]"', '"[-11.76%, -8.55%], [-7.48%, -3.81%], [10.31%, 14.74%]"'),
    ('"Nineteen of the 27 comparison years, all from 2007 to 2025"', '"Nineteen of the 27 comparison years, all 2007 to 2025"'),
    ('"all from 1999 to 2006"', '"1999 to 2006"'),
    ('"largest difference in 2001"', '"largest in 2001"'),
    ('"827 in 2024 and 872 in 2025"', '"827 and 872, equal to annual report counts"'),
    ('"22,754,436 in 2025 and 21,420,560 in 2024"', '"22,754,436 and 21,420,560"'),
    ('"all 24 years with published worker counts"', '"across 24 years with worker counts"'),
    ('"insured workers grew 6.23% while LFS employment grew 0.65%"', '"Insured workers grew 6.23% in 2024-2025 while LFS employment grew 0.65%"'),
    ('"5.40 to coverage growth"', '"5.40 to coverage"'),
    ('"1,195,195 workers"', '"an excess of 1,195,195"'),
    ('"a rise of 2.39%"', '"+2.39%"'),
    ('"fell 56.61%"', '"LFS-denominator rate 56.61%"'),
    ('"Across the 24 paired years"', '"across 24 paired years"'),
    ('claim_u06 = "all five intervals exclude zero, with the accident fatality rate at [-6.57%, -5.18%]" in text',
     'claim_u06 = "exclude zero for all five, with the accident fatality rate at [-6.57%, -5.18%]" in text'),
    ('and "are 1.39 to 1.60 times wider than the OLS intervals" in text,', 'and "are 1.39 to 1.60 times wider than OLS" in text,'),
    ('"ordinary least squares, bootstrap and HAC lag-three intervals exclude zero for all five series, and the HAC intervals are 1.39 to 1.60 times wider than the OLS interval" in text,',
     '"ordinary least squares, bootstrap and HAC lag-three intervals exclude zero for all five series, and HAC intervals are 1.39 to 1.60 times wider than OLS." in text,'),
    ('"the annualised change describes 28 annual observations that contain documented breaks" in text,',
     '"the annualised change describes 28 observations with breaks" in text,'),
    ('"maximum deviation of 0.65 percentage points"', '"maximum deviation 0.65 percentage points"'),
    ('"8102 defines the occupational fatality rate as all occupational deaths per 10,000 insured workers"',
     '"8102 defines the occupational fatality rate as all deaths per 10,000 insured workers"'),
    ('"2,248 divided by 22,754,436 times 10,000, or 0.9879, printed as 0.99"',
     '"2,248/22,754,436 times 10,000 = 0.9879, printed 0.99"'),
    ('"accident fatality rate of 0.38 per 10,000, or 0.3832 on recomputation"',
     '"accident fatality rate of 0.38 per 10,000 (0.3832 recomputed) based on 872 accident deaths"'),
    ('"printed ratio is 2.605"', '"printed ratio 2.605 lies in"'),
    ('"2.6 for 2001, 1.36 for 2010, 1.07 for 2021, 1.10 for 2022 and 0.98 for 2023"',
     '"2.6 (2001), 1.36 (2010), 1.07 (2021), 1.10 (2022) and 0.98 (2023)"'),
    ('"differed by 0.18 percentage points, victims by 42,156 and deaths by 515"',
     '"differed by 0.18 percentage points in rate, 42,156 victims and 515 deaths"'),
    ('"Five 2025 values matched"', '"five 2025 values matched"'),
    ('("A1", "132 of 133", "132 of 133 recomputable year-on-year changes agree", "132 of 133")',
     '("A1", "132 of 133", "132 of 133 recomputable changes agree within rounding", "132 of 133")'),
    ('"separated by 7.126 percentage points, 75.9 times its admissible bound of 0.094"',
     '"separated by 7.126 percentage points, 75.9 times its bound of 0.094"'),
    ('"ordinary least squares, bootstrap and HAC lag-three intervals exclude zero for all five series, and the HAC intervals are 1.39 to 1.60 times wider than the OLS interval" in imp)',
     '"ordinary least squares, bootstrap and HAC lag-three intervals exclude zero for all five series, and HAC intervals are 1.39 to 1.60 times wider than OLS." in imp)'),
    ('"the annualised change describes 28 annual observations that contain documented breaks" in lim',
     '"the annualised change describes 28 observations with breaks" in lim'),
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
