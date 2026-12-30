# -*- coding: utf-8 -*-
import json, hashlib, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
root = r"C:\Users\ThinkBook\Desktop\MyAIWork"
p = root + r"\_ops\submission-locks.json"
raw = open(p, "rb").read()
d = json.loads(raw.decode("utf-8"))
locks = d["locks"]
if isinstance(locks, dict):
    locks = list(locks.values())
print("lock_file updated", d.get("updated"), "total", len(locks), "sha256", hashlib.sha256(raw).hexdigest())
from collections import Counter
print(Counter(x.get("state") for x in locks))
for x in locks:
    s = json.dumps(x, ensure_ascii=False)
    if ("Applied Statistics" in s) or ("oemed-2026-111700" in s) or ("korea-enara" in s) or ("Korea" in s):
        print("HIT LOCK:", x.get("title"), "|", x.get("state"), "|", list(x.get("targets", {}).keys()))
        for k, v in x.get("targets", {}).items():
            print("   target:", k, v.get("state"), v.get("ref"), v.get("locked_at"), v.get("released_at"), v.get("release_reason", "")[:120])

lp = root + r"\投稿台账.md"
lines = open(lp, encoding="utf-8").read().splitlines()
print("ledger lines", len(lines))
hits = [(i + 1, l) for i, l in enumerate(lines)
        if ("Journal of Applied Statistics" in l) or ("oemed-2026-111700" in l)
        or ("韩国" in l) or ("产业灾害" in l) or ("Korea" in l) or ("e-나라지표" in l)]
print("ledger hits", len(hits))
for i, l in hits[-12:]:
    print(i, l[:260])
print("--- ledger tail ---")
for l in lines[-4:]:
    print(l[:220])
