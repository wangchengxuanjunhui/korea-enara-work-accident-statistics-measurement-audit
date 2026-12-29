# -*- coding: utf-8 -*-
"""Round-027 Korea stage 1: routine portal retest (Springer six, Frontiers, ScholarOne)."""
import datetime
import hashlib
import json
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1")
STAGE1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-B-韩国工作事故统计测量审计")
CTX = ssl.create_default_context()

URLS = {
    "springer": [
        "https://submission.springernature.com/",
        "https://submission.nature.com/",
        "https://link.springer.com/journal/10694",
        "https://www.springernature.com/",
        "https://bmcpublichealth.biomedcentral.com/",
        "https://jomtjournal.biomedcentral.com/",
    ],
    "frontiers": ["https://www.frontiersin.org/journals/public-health"],
    "scholarone": [
        "https://mc.manuscriptcentral.com/bmjopen",
        "https://mc.manuscriptcentral.com/oemed",
        "https://mc.manuscriptcentral.com/jpubh",
        "https://mc.manuscriptcentral.com/sjweh",
    ],
}


def probe(u):
    t0 = time.time()
    try:
        req = urllib.request.Request(u, method="GET", headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/125 Safari/537.36"})
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            return {"url": u, "status": r.status, "elapsed": round(time.time() - t0, 2)}
    except urllib.error.HTTPError as e:
        return {"url": u, "status": e.code, "elapsed": round(time.time() - t0, 2)}
    except Exception as e:  # noqa: BLE001
        return {"url": u, "status": None, "elapsed": round(time.time() - t0, 2), "error": repr(e)[:160]}


now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%dT%H:%M:%S+08:00")
out = {"time": now}
for k, urls in URLS.items():
    out[k] = [probe(u) for u in urls]
p = SRC / "portal_retest_stage1_kr_20261229.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
(STAGE1 / "portal_retest_stage1_kr_20261229.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("time", now)
for k in URLS:
    print(k, [(x["url"].split("//")[1].split("/")[0], x["status"], x["elapsed"]) for x in out[k]])
print("sha256", hashlib.sha256(p.read_bytes()).hexdigest(), "bytes", p.stat().st_size)
