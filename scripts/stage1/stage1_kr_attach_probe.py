# -*- coding: utf-8 -*-
"""Try to download Korea index.go.kr attachment files (2025 annual HWP, 2026 Q3 HWPX) for stage 1."""
import urllib.request, ssl, os, zipfile

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
urls = [
    ("kr_att_2025_annual.hwp", "https://www.index.go.kr/unity/potal/FileDown.do?seq=17182&id=1514&div=1"),
    ("kr_att_2026Q3.hwpx", "https://www.index.go.kr/unity/potal/FileDown.do?seq=17920&id=1514&div=1"),
]
for name, u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=40, context=ssl.create_default_context()) as r:
            data = r.read()
            st = r.status
            ctype = r.headers.get("Content-Type")
        print(name, st, ctype, len(data), data[:8])
        open(os.path.join(CACHE, name), "wb").write(data)
    except Exception as e:
        print(name, "ERR", repr(e)[:200])

p = os.path.join(CACHE, "kr_att_2026Q3.hwpx")
if os.path.exists(p) and zipfile.is_zipfile(p):
    z = zipfile.ZipFile(p)
    print(z.namelist()[:25])
