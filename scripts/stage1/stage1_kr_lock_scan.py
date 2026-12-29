# -*- coding: utf-8 -*-
"""Round-027 Korea stage 1: submission-lock snapshot and target journal pre-screen."""
import json, datetime, hashlib, os

BASE = os.path.dirname(os.path.abspath(__file__))
LOCK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\submission-locks.json"
LEDGER = r"C:\Users\ThinkBook\Desktop\MyAIWork\投稿台账.md"

raw = open(LOCK, "rb").read()
d = json.loads(raw.decode("utf-8"))
locks = list(d["locks"].values())
states = {}
for x in locks:
    states[x.get("state")] = states.get(x.get("state"), 0) + 1

CANDIDATES = [
    "Occupational and Environmental Medicine",
    "Scandinavian Journal of Work, Environment & Health",
    "Journal of Public Health",
    "BMJ Open",
    "Annals of Work Exposures and Health",
    "Occupational Medicine",
    "American Journal of Industrial Medicine",
    "Safety and Health at Work",
    "Journal of Occupational Health",
    "Industrial Health",
    "Journal of Occupational and Environmental Medicine",
    "International Journal of Occupational Medicine and Environmental Health",
    "Public Health",
    "Injury Prevention",
    "Safety Science",
    "Journal of Safety Research",
    "Journal of Occupational Medicine and Toxicology",
    "Frontiers in Public Health",
    "Public Health Reports",
    "Medicine (Baltimore)",
    "International Archives of Occupational and Environmental Health",
    "Epidemiology and Health",
    "Annals of Occupational and Environmental Medicine",
]

ledger_lines = open(LEDGER, encoding="utf-8").read().splitlines()
ledger_hits = {}
for c in CANDIDATES:
    hits = []
    for i, ln in enumerate(ledger_lines, 1):
        if c.lower() in ln.lower():
            hits.append({"line": i, "excerpt": ln[:180]})
    ledger_hits[c] = hits

out = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "locks_file": LOCK,
    "locks_bytes": len(raw),
    "locks_sha256": hashlib.sha256(raw).hexdigest(),
    "locks_updated": d.get("updated"),
    "locks_total": len(locks),
    "locks_states": states,
    "ledger_lines": len(ledger_lines),
    "candidates": {},
    "locked_outlets_sample": [],
}
for x in locks:
    for t in (x.get("targets") or {}).values():
        if x.get("state") == "locked":
            out["locked_outlets_sample"].append({
                "outlet": t.get("outlet"), "ref": t.get("ref"),
                "submitted": t.get("submitted"), "title": x.get("title", "")[:80]})

for c in CANDIDATES:
    locked = []
    released = []
    for x in locks:
        for t in (x.get("targets") or {}).values():
            if (t.get("outlet") or "").lower() == c.lower():
                rec = {"ref": t.get("ref"), "submitted": t.get("submitted"),
                       "title": x.get("title", "")[:90], "state": x.get("state")}
                (locked if x.get("state") == "locked" else released).append(rec)
    out["candidates"][c] = {
        "locked": locked,
        "released": released,
        "ledger_hit_count": len(ledger_hits[c]),
        "ledger_hits": ledger_hits[c][:3],
        "available": len(locked) == 0,
    }

p = os.path.join(BASE, "stage1_kr_journal_lock_scan.json")
open(p, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))
print("locks:", len(locks), states, "updated", d.get("updated"))
for c in CANDIDATES:
    v = out["candidates"][c]
    print(f"{'OK ' if v['available'] else 'LOCK'} locked={len(v['locked'])} released={len(v['released'])} ledger={v['ledger_hit_count']}  {c}")
print("sha256", hashlib.sha256(open(p, "rb").read()).hexdigest())
