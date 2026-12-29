# -*- coding: utf-8 -*-
"""Round-027 Korea stage 1: source manifest (HTML pages, annual HWP, quarterly HWPX), SHA-256."""
import os, json, hashlib, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")
RADAR = os.path.abspath(os.path.join(BASE, "..", "..", "round027_radar", "_cache_r27"))

FILES = [
    ("kr_idx1514.html", "https://www.index.go.kr/unify/idx-info.do?idxCd=1514",
     "e-나라지표 1514 산업재해 현황 indicator page (본문·지표해석·유의사항·용어정의·정책정보 첨부목록)", None),
    ("kr_idx1514_stat_full.html",
     "https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?stts_cd=151401&idx_cd=1514&freq=Y&period=1998:2025",
     "e-나라지표 1514 annual statistical table stts_cd=151401, 1998-2025 (10 rows x 28 years)", None),
    ("kr_idx8102.html", "https://www.index.go.kr/unify/idx-info.do?idxCd=8102",
     "e-나라지표 8102 국민 삶의 질 지표: 산재사망률 (indicator text page)", None),
    ("kr_att_2025_annual.hwp", "https://www.index.go.kr/unity/potal/FileDown.do?seq=17182&id=1514&div=1",
     "2025년 산업재해현황(홈페이지).hwp (attachment seq 17182, 등록일 2026-06-25)", "hwp5-ole-zlib"),
    ("kr_att_2026Q2.hwpx", "https://www.index.go.kr/unity/potal/FileDown.do?seq=17656&id=1514&div=1",
     "2026.2분기 산업재해현황(홈페이지).hwpx (attachment seq 17656, 등록일 2026-09-16)", "hwpx-zip-xml"),
    ("kr_att_2026Q3.hwpx", "https://www.index.go.kr/unity/potal/FileDown.do?seq=17920&id=1514&div=1",
     "2026.3분기(누적) 산업재해현황(홈페이지).hwpx (attachment seq 17920, 등록일 2026-12-09)", "hwpx-zip-xml"),
]

manifest = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "files": []}
for name, url, desc, fmt in FILES:
    p = os.path.join(CACHE, name)
    b = open(p, "rb").read()
    rec = {"name": name, "url": url, "desc": desc, "format": fmt, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
    rp = os.path.join(RADAR, name)
    if os.path.isfile(rp):
        rb = open(rp, "rb").read()
        rec["radar_cache_bytes"] = len(rb)
        rec["radar_cache_sha256"] = hashlib.sha256(rb).hexdigest()
        rec["identical_to_radar_cache"] = (rb == b)
    manifest["files"].append(rec)
    print(rec["bytes"], rec["sha256"][:16], rec.get("identical_to_radar_cache"), name)

with open(os.path.join(BASE, "stage1_kr_source_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
print("manifest files:", len(manifest["files"]))
print("sha256", hashlib.sha256(open(os.path.join(BASE, "stage1_kr_source_manifest.json"), "rb").read()).hexdigest())
