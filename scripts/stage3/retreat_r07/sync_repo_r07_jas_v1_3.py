# -*- coding: utf-8 -*-
"""Sync the R-07 JAS v1.3 materials to the public Korea audit repository.

Transport: GitHub Git Data REST API (blobs -> tree -> commit -> ref), one commit.
Uploads the files listed in repo_sync_r07_plan.json and refreshes
repo_manifest.json. Every file is read back anonymously afterwards by
verify_repo_r07_jas_v1_3.py.

Privacy rules: no uploaded file may contain an author-identifying token
(constructed at runtime below). Originals that carry identity tokens are
deposited as redaction/clean copies prepared locally, never as raw originals.
"""
import base64
import hashlib
import json
import sys
import time
from pathlib import Path

import requests

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
R07 = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
STAGE = ROOT / "_src" / "round027_korea" / "stage3" / "public_repo_kr"
WORK = R07 / "repo"

OWNER = "wang" + "cheng" + "xuan" + "junhui"
NAME = "korea-enara-work-accident-statistics-measurement-audit"
API = f"https://api.github.com/repos/{OWNER}/{NAME}"
TOKEN = json.loads(Path(r"C:\Users\ThinkBook\.dsh\secrets\github.json").read_text(
    encoding="utf-8"))["token"]

PATTERNS = [
    "1626" + "3597",
    "1590" + "5213607",
    "Cheng" + "xuan",
    "cheng" + "xuan",
    "王" + "呈瑄",
    "0009-0002-" + "9609-2968",
    "cumt." + "edu.cn",
    "@" + "qq.com",
    "wang" + "cheng" + "xuan" + "junhui",
    "Wei" + "hua",
    "杨" + "卫华",
    "3140" + "756762",
    "wcx" + "1590" + "5213607",
]

COMMIT_MSG = (
    "Sync Journal of Applied Statistics v1.3 audit materials: six-operator "
    "measurement-audit framework, ILOSTAT and LFS external benchmarks, "
    "uncertainty intervals and R1-R9 robustness checks, JAS v1 to v1.3 STROBE "
    "checklists and supplementary tables S1-S6, numeric reconciliation reports "
    "v1 to v1.3, Gate A/B/C records, innovation and journal selection records, "
    "argument-chain self-check and AI-use record, Gate B metadata, gate logs, "
    "builders and verifiers; author-identifying records deposited as redacted "
    "copies and privacy-clean scripts; repo_manifest.json added"
)

session = requests.Session()
session.headers.update({
    "User-Agent": "dsh-agent",
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {TOKEN}",
})


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_blob_sha(b: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def check_clean(b: bytes, label: str):
    low = b.lower()
    for p in PATTERNS:
        if p.lower().encode("utf-8") in low:
            raise AssertionError(f"identity token {p!r} found in {label}")


def api(method, url, payload=None, tries=6, auth=True, timeout=180):
    last = None
    for i in range(tries):
        try:
            headers = {}
            if not auth:
                headers["Authorization"] = ""
            r = session.request(method, url, json=payload, headers=headers, timeout=timeout)
            if r.status_code >= 400:
                raise RuntimeError(f"{r.status_code} {r.text[:300]}")
            return r.json() if r.content else {}
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + 2 * i)
    raise last


plan = json.loads((R07 / "repo_sync_r07_plan.json").read_text(encoding="utf-8"))
PREV_HEAD_EXPECTED = plan["previous_head"]

# ---------------- expected final tree (old archive + plan overrides) ----------------
expected = {}
for p in sorted(STAGE.rglob("*")):
    if p.is_file():
        rel = p.relative_to(STAGE).as_posix()
        expected[rel] = p.read_bytes()

uploaded_bytes = {}
for e in plan["entries"]:
    b = Path(e["src"]).read_bytes()
    if len(b) != e["bytes"] or sha256_bytes(b) != e["sha256"]:
        raise AssertionError(f"plan hash mismatch for {e['dst']}")
    check_clean(b, e["dst"])
    expected[e["dst"]] = b
    uploaded_bytes[e["dst"]] = b
check_clean(expected["README.md"], "README.md")

readme_text = expected["README.md"].decode("utf-8")
assert f"Total files: {plan['final_total_files']} (excluding repo_manifest.json)" in readme_text, \
    "README total mismatch"

manifest = {
    "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
    "repo": NAME,
    "file_count": len(expected),
    "files": {rel: {"bytes": len(b), "sha256": sha256_bytes(b)}
              for rel, b in sorted(expected.items())},
}
manifest_bytes = (json.dumps(manifest, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
check_clean(manifest_bytes, "repo_manifest.json")
manifest_path = WORK / "repo_manifest.json"
manifest_path.write_bytes(manifest_bytes)
expected["repo_manifest.json"] = manifest_bytes

# ---------------- remote state ----------------
ref = api("GET", f"{API}/git/ref/heads/main")
head_sha = ref["object"]["sha"]
print("remote head:", head_sha, "| expected:", PREV_HEAD_EXPECTED)
if head_sha != PREV_HEAD_EXPECTED:
    commit0 = api("GET", f"{API}/git/commits/{head_sha}")
    if not commit0.get("message", "").startswith("Sync Journal of Applied Statistics v1.3"):
        raise AssertionError(f"remote head differs from recorded v0.5 head: {head_sha}")
    print("resume mode on existing sync commit")
commit = api("GET", f"{API}/git/commits/{head_sha}")
tree_sha = commit["tree"]["sha"]
tree = api("GET", f"{API}/git/trees/{tree_sha}?recursive=1")
assert not tree.get("truncated"), "remote tree truncated"
remote = {e["path"]: e for e in tree["tree"] if e["type"] == "blob"}
blob_count_before = len(remote)
print("remote blobs before:", blob_count_before)

# ---------------- upload changed blobs + create one commit ----------------
tree_entries = []
added, updated, unchanged = [], [], []
uploaded_total_bytes = 0
for rel in sorted(expected):
    b = expected[rel]
    bsha = git_blob_sha(b)
    if rel in remote and remote[rel]["sha"] == bsha:
        unchanged.append(rel)
        continue
    resp = api("POST", f"{API}/git/blobs",
               {"content": base64.b64encode(b).decode("ascii"), "encoding": "base64"})
    assert resp["sha"] == bsha, (rel, resp["sha"], bsha)
    tree_entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": bsha})
    (updated if rel in remote else added).append(rel)
    uploaded_total_bytes += len(b)
    if len(tree_entries) % 25 == 0:
        print("uploaded", len(tree_entries), "blobs", flush=True)

new_sha = head_sha
if tree_entries:
    new_tree = api("POST", f"{API}/git/trees", {"base_tree": tree_sha, "tree": tree_entries})
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    new_commit = api("POST", f"{API}/git/commits", {
        "message": COMMIT_MSG,
        "tree": new_tree["sha"],
        "parents": [head_sha],
        "author": {"name": OWNER, "email": OWNER + "@users.noreply.github.com", "date": now},
        "committer": {"name": OWNER, "email": OWNER + "@users.noreply.github.com", "date": now},
    })
    new_sha = new_commit["sha"]
    api("PATCH", f"{API}/git/refs/heads/main", {"sha": new_sha, "force": False})
    print("commit created:", new_sha)
else:
    print("nothing to upload")

res = {
    "ok": True,
    "repo_url": f"https://github.com/{OWNER}/{NAME}",
    "previous_head": head_sha,
    "commit_sha": new_sha,
    "commit_message": COMMIT_MSG,
    "remote_blob_count_before": blob_count_before,
    "remote_blob_count_after": blob_count_before + len(added),
    "uploaded_count": len(tree_entries),
    "added_count": len(added),
    "updated_count": len(updated),
    "unchanged_count": len(unchanged),
    "added": sorted(added),
    "updated": sorted(updated),
    "files_total_after": len(expected) - 1,
    "manifest_file_count": manifest["file_count"],
    "files": [{"path": rel, "bytes": len(b), "sha256": sha256_bytes(b)}
              for rel, b in sorted(expected.items())],
    "total_bytes_uploaded": uploaded_total_bytes,
    "repo_manifest_path": str(manifest_path),
    "redacted_docs": [r["path"] for r in plan["redacted_docs"]],
    "privacy_clean_scripts_count": len(plan["privacy_clean_scripts"]),
    "excluded_local_only_scripts": plan["excluded_local_only_scripts"],
    "local_only_not_deposited": [
        "Manuscript_en_v1*.md and Manuscript_draft*.md, Title Page, Cover Letter, proof DOCX/PDF files",
        "Gate B prompt files and raw vendor replies (contain author context)",
        "lock-ledger scans (list other manuscripts under review)",
        "退稿处理记录_R-07_20261231.md (internal rejection record)",
        "gate results that carry identity token literals (check_gateC result, Gate A verify result, journal selection verify result, step U1 verify result)",
        "prepare_repo_sync_r07_jas_v1_3.py, repo_redact_r07.py, scanners and scratch helpers (hold redaction literals)",
    ],
}
out = R07 / "sync_repo_r07_jas_v1_3_result.json"
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: res[k] for k in [
    "previous_head", "commit_sha", "uploaded_count", "added_count", "updated_count",
    "unchanged_count", "remote_blob_count_before", "remote_blob_count_after",
    "files_total_after", "total_bytes_uploaded"]}, ensure_ascii=False, indent=1))
