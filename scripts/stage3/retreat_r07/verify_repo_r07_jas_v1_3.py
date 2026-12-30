# -*- coding: utf-8 -*-
"""Anonymous read-back verification of the R-07 JAS v1.3 public repository sync.

Downloads the repository archive without a token, compares every file with
the local expected set recorded by sync_repo_r07_jas_v1_3.py, checks the
repository manifest, README, identity-token absence and historical key files.
Writes verify_repo_r07_jas_v1_3_result.json with a PASS verdict.
"""
import hashlib
import io
import json
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

import requests

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
R07 = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
STAGE = ROOT / "_src" / "round027_korea" / "stage3" / "public_repo_kr"
WORK = R07 / "repo"

OWNER = "wang" + "cheng" + "xuan" + "junhui"
NAME = "korea-enara-work-accident-statistics-measurement-audit"
API = f"https://api.github.com/repos/{OWNER}/{NAME}"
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
REDACTED_HEADER_PREFIX = "> 公开仓库脱敏副本（2026-12-31）"
REDACTED_DOCS = [
    "docs/门A_逐页目检记录_en_v1_JAS_2026-12-31.md",
    "docs/门C_机械检查记录_en_v1.3_JAS_2026-12-31.md",
    "docs/目标刊推荐_改投_JAS_20261231.md",
    "docs/论证链自检.md",
    "docs/AI使用记录.md",
]
HISTORICAL = [
    "data/stage2/stage2_kr_results.json",
    "data/stage2/stage2_kr_verify_result.json",
    "data/panels/kr_annual_1998_2025_panel.csv",
    "data/source_snapshots/kaohn_2002_text.txt",
    "figures/Figure1_Korea_annual_series_breaks.png",
    "figures/figure_sources.json",
    "docs/STROBE_checklist_en_v5_Korea.md",
    "docs/Table_S1_full_series_1998_2025.md",
    "gates/stage3_v05_numbers_reconciliation.json",
    "scripts/stage2/build_stage2_kr.py",
]

checks = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
    if not cond:
        raise AssertionError(f"{name}: {detail}")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def anon(url, timeout=180):
    last = None
    for i in range(5):
        try:
            r = requests.get(url, headers={"User-Agent": "dsh-agent-anon"}, timeout=timeout)
            if r.status_code >= 400:
                raise RuntimeError(f"{r.status_code}")
            return r.content
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + 2 * i)
    raise last


sync_res = json.loads((R07 / "sync_repo_r07_jas_v1_3_result.json").read_text(encoding="utf-8"))
plan = json.loads((R07 / "repo_sync_r07_plan.json").read_text(encoding="utf-8"))
commit_sha = sync_res["commit_sha"]
expected = {f["path"]: f for f in sync_res["files"]}
manifest_path = WORK / "repo_manifest.json"
manifest_local = json.loads(manifest_path.read_text(encoding="utf-8"))

# ---- anonymous REST metadata ----
meta = json.loads(anon(API))
check("repo private is false", meta["private"] is False, meta["private"])
check("default branch main", meta["default_branch"] == "main", meta["default_branch"])
ref = json.loads(anon(API + "/git/ref/heads/main"))
check("anon head equals sync commit", ref["object"]["sha"] == commit_sha,
      (ref["object"]["sha"], commit_sha))
check("commit sha != previous head", commit_sha != sync_res["previous_head"],
      commit_sha)

# ---- anonymous codeload archive ----
zip_url = f"https://codeload.github.com/{OWNER}/{NAME}/zip/refs/heads/main"
zb = anon(zip_url, timeout=300)
zip_path = WORK / "_repo_main_r07_jas_v1_3.zip"
zip_path.write_bytes(zb)
check("archive size plausible", len(zb) > 20_000_000, len(zb))
zf = zipfile.ZipFile(io.BytesIO(zb))
remote = {}
raw_by_path = {}
for n in zf.namelist():
    if n.endswith("/"):
        continue
    rel = n.split("/", 1)[1] if "/" in n else n
    raw = zf.read(n)
    remote[rel] = {"bytes": len(raw), "sha256": sha(raw)}
    raw_by_path[rel] = raw

check("archive file count equals expected", len(remote) == len(expected),
      (len(remote), len(expected)))
check("archive extra files none", not (set(remote) - set(expected)),
      sorted(set(remote) - set(expected))[:5])
check("archive missing files none", not (set(expected) - set(remote)),
      sorted(set(expected) - set(remote))[:5])
mismatch = [k for k in sorted(expected) if remote.get(k) != {
    "bytes": expected[k]["bytes"], "sha256": expected[k]["sha256"]}]
check("all files match local expected", not mismatch, mismatch[:5])

# ---- manifest ----
manifest_remote = json.loads(raw_by_path["repo_manifest.json"].decode("utf-8"))
check("manifest file_count", manifest_remote["file_count"] == len(remote) - 1,
      (manifest_remote["file_count"], len(remote) - 1))
check("manifest keys equal archive minus itself",
      set(manifest_remote["files"]) == set(remote) - {"repo_manifest.json"},
      len(manifest_remote["files"]))
man_bad = [k for k, v in manifest_remote["files"].items()
           if v != {"bytes": remote[k]["bytes"], "sha256": remote[k]["sha256"]}]
check("manifest entries match archive", not man_bad, man_bad[:5])
check("manifest equals local manifest file", manifest_remote == manifest_local)
check("manifest file is in archive",
      raw_by_path["repo_manifest.json"] == manifest_path.read_bytes())

# ---- README checks ----
readme = raw_by_path["README.md"].decode("utf-8")
rn = " ".join(readme.split())
total = len(remote) - 1
readme_checks = {
    "journal_name": "Journal of Applied Statistics" in rn,
    "version_v1.3": "v1.3" in rn,
    "no_manuscript_copy_statement": "no manuscript copy" in readme.lower(),
    "mentions_panels": "data/panels" in rn,
    "mentions_figures": "figures/" in rn,
    "mentions_indicator_8102": "8102" in rn,
    "mentions_ilostat": "ILOSTAT" in rn,
    "total_count": f"Total files: {total} (excluding repo_manifest.json)" in rn,
    "numeric_checks": "507 assertions" in rn,
    "strobe_check": "33/33 = 100%" in rn,
    "quality_gate": "100/100" in rn,
    "gate_b_vendors": "three independent vendors" in rn,
    "benchmark_files": "data/benchmark/ilostat_r07/" in rn,
    "no_phone": "1590" + "5213607" not in readme,
    "no_at_sign": "@" not in readme,
    "no_identity_tokens": not any(p.lower() in readme.lower() for p in PATTERNS),
}
for k, v in readme_checks.items():
    check("README " + k, v)

# ---- identity scan across every archive file ----
hits = []
for rel, raw in raw_by_path.items():
    low = raw.lower()
    for p in PATTERNS:
        if p.lower().encode("utf-8") in low:
            hits.append({"path": rel, "token": p})
check("identity tokens zero across archive", not hits, hits[:5])

# ---- no manuscript / submission copies ----
bad_names = [rel for rel in remote if any(seg in rel for seg in [
    "Manuscript_en_v", "Manuscript_draft", "Title_Page", "Cover_Letter",
    "GateA_proof", "投稿包", "投稿就绪", "投稿前检查", "manuscript/"])]
check("no manuscript or submission copies", not bad_names, bad_names[:5])
bad_office = [rel for rel in remote if rel.lower().endswith((".docx", ".pdf"))
              and not rel.startswith("data/source_snapshots/")]
check("docx/pdf only among frozen official source snapshots", not bad_office, bad_office[:5])
check("v1.3 manuscript hash absent",
      "6640bd3210ce" not in {v["sha256"][:12] for v in remote.values()},
      "6640bd3210ce")

# ---- key new content ----
strobe = raw_by_path["docs/STROBE_checklist_en_v1_3_JAS.md"].decode("utf-8")
check("STROBE v1.3 hash prefix",
      remote["docs/STROBE_checklist_en_v1_3_JAS.md"]["sha256"].startswith("89669989"),
      remote["docs/STROBE_checklist_en_v1_3_JAS.md"]["sha256"])
check("STROBE v1.3 content", "Reported" in strobe and "v1_3" in strobe and "33" in strobe)
numdoc = raw_by_path["docs/数字对账_en_v1.3_JAS_2026-12-31.md"].decode("utf-8")
check("numbers report content",
      "507" in numdoc and "v1.3" in numdoc and "0.0939" in numdoc and "2.577982" in numdoc)
supp = raw_by_path["docs/Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md"].decode("utf-8")
check("supplementary S1-S6", "Table S6" in supp and "Table S1" in supp)
selfdoc = raw_by_path["docs/论证链自检.md"].decode("utf-8")
check("self-check content",
      "新版手册已读（2026-12-30）" in selfdoc and "第③步 U19 公开仓库同步" in selfdoc)
aidoc = raw_by_path["docs/AI使用记录.md"].decode("utf-8")
check("AI record content",
      "用途" in aidoc and "披露声明" in aidoc and "U19 公开仓库同步" in aidoc)
gateb = raw_by_path["docs/对抗自审_JAS_v1.2_20261231.md"].decode("utf-8")
check("Gate B v1.2 record content", "No P0 remains" in gateb and "v1.2" in gateb)
ilostat = [r for r in remote if r.startswith("data/benchmark/ilostat_r07/")]
check("ILOSTAT benchmark files 7", len(ilostat) == 7, ilostat)
check("ILOSTAT fatal rate present",
      "data/benchmark/ilostat_r07/INJ_FATL_SEX_MIG_RT_A_KOR.csv" in remote
      and "data/benchmark/ilostat_r07/EMP_TEMP_SEX_AGE_NB_A_KOR.csv" in remote)
check("JAS gates present",
      "gates/gateB_kr_v1_2_JAS_meta.json" in remote
      and "gates/gate_a_proof_korea_v1_3_meta.json" in remote
      and "gates/gateC_v1_3_JAS_summary.json" in remote
      and "gates/check_numbers_en_v1_3_JAS_result.json" in remote)
check("retreat_r07 script count", len([r for r in remote
      if r.startswith("scripts/stage3/retreat_r07/")]) >= 155,
      len([r for r in remote if r.startswith("scripts/stage3/retreat_r07/")]))
clean_scripts = [e["dst"] for e in plan["entries"] if e["kind"] == "scripts_clean"]
check("privacy-clean script copies 24", len(clean_scripts) == 24, len(clean_scripts))
compile_bad = []
for rel in clean_scripts:
    if rel not in raw_by_path:
        compile_bad.append(rel + ":missing")
        continue
    try:
        compile(raw_by_path[rel].decode("utf-8"), rel, "exec")
    except Exception as e:  # noqa: BLE001
        compile_bad.append(rel + ":" + str(e)[:60])
check("privacy-clean scripts compile", not compile_bad, compile_bad[:3])

# ---- redacted copies ----
for rel in REDACTED_DOCS:
    check("redacted exists " + rel.split("/")[-1], rel in raw_by_path)
    txt = raw_by_path[rel].decode("utf-8")
    check("redacted header " + rel.split("/")[-1], REDACTED_HEADER_PREFIX in txt)
    check("redacted clean " + rel.split("/")[-1],
          not any(p.lower() in txt.lower() for p in PATTERNS))

# ---- historical key files unchanged ----
hist_bad = []
for rel in HISTORICAL:
    local = STAGE / rel
    if not local.exists() or sha(local.read_bytes()) != remote.get(rel, {}).get("sha256"):
        hist_bad.append(rel)
check("historical key files 10/10 unchanged", not hist_bad, hist_bad)

# ---- updated files match stage-3 sources ----
for rel, src in [("docs/创新性评估.md", S3 / "创新性评估.md"),
                 ("gates/Quality_gate_report.md", S3 / "Quality_gate_report.md")]:
    check("updated file " + rel, rel in remote and remote[rel]["sha256"] == sha(src.read_bytes()))

summary = {
    "generated_at": "2026-12-31",
    "repo_url": sync_res["repo_url"],
    "commit_sha": commit_sha,
    "archive_url": zip_url,
    "archive_bytes": len(zb),
    "archive_sha256": sha(zb),
    "archive_files": len(remote),
    "expected_files": len(expected),
    "manifest_file_count": manifest_remote["file_count"],
    "mismatches": mismatch,
    "identity_hits": hits,
    "readme_checks": readme_checks,
    "historical_key_files_checked": len(HISTORICAL),
    "n_checks": len(checks),
    "n_failed": sum(1 for c in checks if not c["ok"]),
    "verdict": "PASS" if all(c["ok"] for c in checks) else "FAIL",
    "checks": checks,
}
out = R07 / "verify_repo_r07_jas_v1_3_result.json"
out.write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in summary.items() if k != "checks"},
                 ensure_ascii=False, indent=1))
if summary["verdict"] != "PASS":
    raise SystemExit(1)
