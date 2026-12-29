import os, struct, zlib, olefile
BASE=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1"
p=os.path.join(BASE,"_cache","kr_att_2025_annual.hwp")
ole=olefile.OleFileIO(p)
names=["/".join(n) for n in ole.listdir()]
hdr=ole.openstream("FileHeader").read()
props=struct.unpack("<I",hdr[36:40])[0]
out=[]
for sec in ["BodyText/Section0","BodyText/Section1"]:
    if sec not in names: continue
    data=ole.openstream(sec).read()
    if props & 1:
        data=zlib.decompress(data,-15)
    pos=0; n=len(data); txts=[]
    while pos+4<=n:
        h=struct.unpack("<I",data[pos:pos+4])[0]; pos+=4
        tag=h&0x3FF; size=(h>>20)&0xFFF
        if size==0xFFF:
            if pos+4>n: break
            size=struct.unpack("<I",data[pos:pos+4])[0]; pos+=4
        if pos+size>n: break
        if tag==67:
            chunk=data[pos:pos+size]
            txts.append(chunk.decode("utf-16le",errors="ignore"))
        pos+=size
    raw="".join(txts)
    clean="".join(ch if (ch>=" " or ch in "\n\t") else " " for ch in raw)
    out.append(clean); print(sec,"len",len(clean))
text="\n".join(out)
open(os.path.join(BASE,"_cache","kr_att_2025_annual_text.txt"),"w",encoding="utf-8").write(text)
print(text[:3000])
