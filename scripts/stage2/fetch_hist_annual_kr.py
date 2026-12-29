# -*- coding: utf-8 -*-
"""韩国 1514 指标页历史年度报告 HWP 下载（阶段 2 条件二/三：2003 失配与 2014/2015/2018 断点）。"""
import hashlib, json, os, ssl, time, urllib.error, urllib.request
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage2")
CACHE = BASE / "_cache"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
CTX = ssl.create_default_context()

TARGETS = [
    ("kr_att_2010_annual.hwp", 26, "1012월_산재통계(최종).hwp (2010 annual, 등록 2011-02-28)"),
    ("kr_att_2013_annual.hwp", 33, "1312월_산재통계_인터넷.hwp (2013 annual, 등록 2014-05-21)"),
    ("kr_att_2014_annual.hwp", 37, "1412월_산재통계_인터넷.hwp (2014 annual, 등록 2015-02-26)"),
    ("kr_att_2015_annual.hwp", 41, "1512월_산재통계_인터넷.hwp (2015 annual, 등록 2016-07-19)"),
    ("kr_att_2017_annual.hwp", 49, "1712월_산재통계_인터넷.hwp (2017 annual, 등록 2018-04-30)"),
    ("kr_att_2018_annual.hwp", 53, "1812월_산재통계.hwp (2018 annual, 등록 2019-08-16)"),
    ("kr_att_2019_annual.hwp", 57, "2019년 12월말_산재통계(홈페이지 게시).hwp (2019 annual)"),
    ("kr_att_2021_annual.hwp", 13975, "2021.12월말 산업재해현황(홈페이지).hwp (2021 annual)"),
    ("kr_att_2024_annual.hwp", 15607, "2024년 산업재해현황(홈페이지).hwp (2024 annual)"),
    ("kr_att_2007.zip", 23, "07년_산재통계.zip (2007 archive zip)"),
    ("kr_att_2008.zip", 24, "08년_산재통계.zip (2008 archive zip)"),
    ("kr_att_2009.zip", 25, "09년_산재통계.zip (2009 archive zip)"),
]

out = []
for name, seq, desc in TARGETS:
    url = f"https://www.index.go.kr/unity/potal/FileDown.do?seq={seq}&id=1514&div=1"
    t0 = time.time()
    e = {"name": name, "seq": seq, "desc": desc, "url": url}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=40, context=CTX) as r:
            data = r.read()
            e["status"] = r.status
            e["content_type"] = r.headers.get("Content-Type")
            e["content_disposition"] = r.headers.get("Content-Disposition")
        e["bytes"] = len(data)
        e["sha256"] = hashlib.sha256(data).hexdigest()
        e["magic"] = data[:8].hex()
        (CACHE / name).write_bytes(data)
        e["saved"] = str(CACHE / name)
    except Exception as ex:  # noqa: BLE001
        e["error"] = repr(ex)[:200]
        e["status"] = getattr(ex, "code", None)
    e["elapsed"] = round(time.time() - t0, 2)
    out.append(e)
    print(e.get("status"), e.get("bytes"), e.get("magic"), e.get("elapsed"), name)

(BASE / "hist_annual_fetch_manifest.json").write_text(
    json.dumps({"generated_at": time.strftime("%Y-%m-%d %H:%M:%S"), "items": out},
               ensure_ascii=False, indent=2), encoding="utf-8")
print("saved manifest")
