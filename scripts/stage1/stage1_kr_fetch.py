# -*- coding: utf-8 -*-
"""round-027 韩国 index.go.kr 산업재해 현황 (idxCd=1514) 阶段 1：下载官方源并冻结 SHA-256 清单。"""
import os, json, hashlib, time, urllib.request, urllib.error, ssl, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
RADAR = os.path.abspath(os.path.join(BASE, "..", "..", "round027_radar", "_cache_r27"))
CACHE = os.path.join(BASE, "_cache")
os.makedirs(CACHE, exist_ok=True)

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
TARGETS = [
    ("kr_idx1514.html", "https://www.index.go.kr/unify/idx-info.do?idxCd=1514",
     "e-나라지표 1514 산업재해 현황 (indicator page)"),
    ("kr_idx1514_stat_full.html",
     "https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?stts_cd=151401&idx_cd=1514&freq=Y&period=1998:2025",
     "e-나라지표 1514 산업재해 현황 annual statistical table 1998-2025 (stts_cd=151401)"),
    ("kr_idx8102.html", "https://www.index.go.kr/unify/idx-info.do?idxCd=8102",
     "e-나라지표 8102 국민 삶의 질 지표: 산재사망률 (quality-of-life indicator page)"),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


manifest = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "files": []}
for name, url, title in TARGETS:
    t0 = time.time()
    entry = {"name": name, "url": url, "title": title}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30, context=ssl.create_default_context()) as r:
            data = r.read()
            entry["status"] = r.status
        entry["bytes"] = len(data)
        entry["sha256"] = sha(data)
        entry["elapsed"] = round(time.time() - t0, 2)
        with open(os.path.join(CACHE, name), "wb") as f:
            f.write(data)
        rp = os.path.join(RADAR, name)
        if os.path.isfile(rp):
            old = open(rp, "rb").read()
            entry["radar_cache_bytes"] = len(old)
            entry["radar_cache_sha256"] = sha(old)
            entry["identical_to_radar_cache"] = (old == data)
        else:
            entry["identical_to_radar_cache"] = None
    except Exception as e:
        entry["status"] = getattr(e, "code", "ERR")
        entry["error"] = str(e)[:200]
        # fall back to radar cache if live fetch fails
        rp = os.path.join(RADAR, name)
        if os.path.isfile(rp):
            old = open(rp, "rb").read()
            with open(os.path.join(CACHE, name), "wb") as f:
                f.write(old)
            entry["fallback_radar_cache"] = True
            entry["bytes"] = len(old)
            entry["sha256"] = sha(old)
    manifest["files"].append(entry)
    print(entry.get("status"), entry.get("bytes"), entry.get("sha256", "")[:16], entry.get("identical_to_radar_cache"), name)

with open(os.path.join(BASE, "stage1_kr_source_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
print("manifest written")
