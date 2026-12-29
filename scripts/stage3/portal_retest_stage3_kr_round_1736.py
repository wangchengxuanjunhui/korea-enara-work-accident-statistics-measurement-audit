# -*- coding: utf-8 -*-
"""Single-round portal retest for round-027 Korea stage 3 (no retries, no multi-path spinning)."""
import datetime
import json
import ssl
import time
import urllib.request

OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\portal_retest_stage3_kr_round_20261229_1736.json"
URLS = [
    ("springer", "submission.springernature.com", "https://submission.springernature.com/"),
    ("springer", "submission.nature.com", "https://submission.nature.com/"),
    ("springer", "link.springer.com/journal/10694", "https://link.springer.com/journal/10694"),
    ("springer", "www.springernature.com", "https://www.springernature.com/"),
    ("springer", "bmcpublichealth.biomedcentral.com", "https://bmcpublichealth.biomedcentral.com/"),
    ("springer", "jomtjournal.biomedcentral.com", "https://jomtjournal.biomedcentral.com/"),
    ("frontiers", "frontiersin.org", "https://www.frontiersin.org/"),
    ("scholarone", "mc.manuscriptcentral.com/bmjopen", "https://mc.manuscriptcentral.com/bmjopen"),
    ("scholarone", "mc.manuscriptcentral.com/oemed", "https://mc.manuscriptcentral.com/oemed"),
    ("scholarone", "mc.manuscriptcentral.com/jpubh", "https://mc.manuscriptcentral.com/jpubh"),
    ("scholarone", "mc.manuscriptcentral.com/sjweh", "https://mc.manuscriptcentral.com/sjweh"),
    ("oem", "oem.bmj.com", "https://oem.bmj.com/"),
    ("oem", "oem.bmj.com/pages/about/", "https://oem.bmj.com/pages/about/"),
    ("oem", "oem.bmj.com/pages/authors/", "https://oem.bmj.com/pages/authors/"),
]


def probe(url):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
            return {"status": r.status, "elapsed_s": round(time.time() - t0, 2), "error": None}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "elapsed_s": round(time.time() - t0, 2), "error": None}
    except Exception as e:  # noqa: BLE001
        return {"status": None, "elapsed_s": round(time.time() - t0, 2), "error": repr(e)}


def main():
    res = {"tested_at": datetime.datetime.now().isoformat(timespec="seconds"), "method": "HEAD", "items": []}
    for group, name, url in URLS:
        r = probe(url)
        r.update({"group": group, "name": name, "url": url})
        res["items"].append(r)
        print(group, name, r["status"], r["elapsed_s"], r["error"])
    res["summary"] = {}
    for g in sorted({i["group"] for i in res["items"]}):
        vals = [i["status"] for i in res["items"] if i["group"] == g]
        res["summary"][g] = {"statuses": vals, "all_503": all(v == 503 for v in vals) if vals else None,
                             "any_200": any(v == 200 for v in vals)}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved", OUT)


if __name__ == "__main__":
    main()


