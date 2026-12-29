import zipfile, re, os, html
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\_cache\kr_att_2026Q3.hwpx"
z=zipfile.ZipFile(p)
xml=z.read("Contents/section0.xml").decode("utf-8","ignore")
txts=re.findall(r"<hp:t(?=[ >])[^>]*>([\s\S]*?)</hp:t>", xml)
txt="".join(html.unescape(t) for t in txts)
print(len(txts), len(txt))
out=os.path.join(os.path.dirname(p),"kr_att_2026Q3_text.txt")
open(out,"w",encoding="utf-8").write(txt)
print(txt[:2500])
