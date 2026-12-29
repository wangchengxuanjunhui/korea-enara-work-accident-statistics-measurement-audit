# -*- coding: utf-8 -*-
"""提取 1514 历史年度报告 HWP 文本（HWP 5.0 OLE BodyText 流 + HWPTAG_PARA_TEXT=67）。"""
import json, os, struct, zlib, zipfile
from pathlib import Path
import olefile

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage2")
CACHE = BASE / "_cache"
NAMES = [
    "kr_att_2010_annual", "kr_att_2013_annual", "kr_att_2014_annual",
    "kr_att_2015_annual", "kr_att_2017_annual", "kr_att_2018_annual",
    "kr_att_2019_annual", "kr_att_2021_annual", "kr_att_2024_annual",
]


def extract_hwp(p: Path) -> str:
    ole = olefile.OleFileIO(str(p))
    names = ["/".join(n) for n in ole.listdir()]
    hdr = ole.openstream("FileHeader").read()
    props = struct.unpack("<I", hdr[36:40])[0]
    compressed = bool(props & 1)
    out = []
    secs = sorted([n for n in names if n.startswith("BodyText/Section")])
    for sec in secs:
        data = ole.openstream(sec).read()
        if compressed:
            try:
                data = zlib.decompress(data, -15)
            except Exception:
                pass
        pos = 0
        n = len(data)
        txts = []
        while pos + 4 <= n:
            h = struct.unpack("<I", data[pos:pos + 4])[0]
            pos += 4
            tag = h & 0x3FF
            size = (h >> 20) & 0xFFF
            if size == 0xFFF:
                if pos + 4 > n:
                    break
                size = struct.unpack("<I", data[pos:pos + 4])[0]
                pos += 4
            if pos + size > n:
                break
            if tag == 67:
                chunk = data[pos:pos + size]
                txts.append(chunk.decode("utf-16le", errors="ignore"))
            pos += size
        raw = "".join(txts)
        clean = "".join(ch if (ch >= " " or ch in "\n\t") else " " for ch in raw)
        out.append(clean)
    ole.close()
    return "\n".join(out)


manifest = {"files": []}
for nm in NAMES:
    p = CACHE / (nm + ".hwp")
    txt = extract_hwp(p)
    outp = CACHE / (nm + "_text.txt")
    outp.write_text(txt, encoding="utf-8")
    manifest["files"].append({"name": nm, "bytes": p.stat().st_size, "text_chars": len(txt)})
    print(nm, p.stat().st_size, len(txt), "|", txt[:120].replace("\n", " "))

# inspect zips
for z in ["kr_att_2007.zip", "kr_att_2008.zip", "kr_att_2009.zip"]:
    zp = CACHE / z
    if zp.exists():
        try:
            zz = zipfile.ZipFile(zp)
            print(z, "entries", len(zz.namelist()))
            for i in zz.infolist()[:20]:
                print("   ", i.filename, i.file_size)
        except Exception as e:
            print(z, "zip err", repr(e)[:120])

(BASE / "hist_annual_extract_manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("done")
