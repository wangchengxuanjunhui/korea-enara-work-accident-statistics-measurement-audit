import urllib.request, ssl, os, zipfile, re, html
base=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\_cache"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
u="https://www.index.go.kr/unity/potal/FileDown.do?seq=17656&id=1514&div=1"
name="kr_att_2026Q2.hwpx"
req=urllib.request.Request(u,headers={"User-Agent":UA})
with urllib.request.urlopen(req,timeout=40,context=ssl.create_default_context()) as r:
    data=r.read(); print(r.status, len(data), data[:4])
open(os.path.join(base,name),"wb").write(data)
z=zipfile.ZipFile(os.path.join(base,name))
xml=z.read("Contents/section0.xml").decode("utf-8","ignore")
txts=re.findall(r"<hp:t(?=[ >])[^>]*>([\s\S]*?)</hp:t>", xml)
txt="".join(html.unescape(t) for t in txts)
open(os.path.join(base,"kr_att_2026Q2_text.txt"),"w",encoding="utf-8").write(txt)
print(txt[:1200])
