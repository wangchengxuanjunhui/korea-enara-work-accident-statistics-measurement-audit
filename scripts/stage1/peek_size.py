t=open(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\_cache\kr_att_2025_annual_text.txt",encoding="utf-8").read()
i=t.find("○ 규모별")
print(t[i:i+2200].replace("\t"," | ")[:2200])
