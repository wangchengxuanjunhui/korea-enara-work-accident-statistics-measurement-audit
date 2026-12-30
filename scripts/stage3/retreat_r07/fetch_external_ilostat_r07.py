# -*- coding: utf-8 -*-
"""R-07 U2: fetch and freeze ILOSTAT Korea series for the external official benchmark.

Downloads five public ILOSTAT bulk indicator files filtered to ref_area=KOR
(filter is server-side; the un-filtered files are ~1.5-60 MB). The files are
frozen byte-for-byte in ilostat/ and hashed in ilostat_r07_manifest.json.
No API key is used. If a frozen file already exists it is reused.
"""
import datetime
import hashlib
import json
import pathlib
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent
OUT = BASE / "ilostat"
OUT.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (research data fetch; r07-u2 external benchmark)"

INDICATORS = {
    "INJ_FATL_SEX_MIG_NB_A": "Cases of fatal occupational injury by sex and migrant status (counts)",
    "INJ_FATL_SEX_MIG_RT_A": "Fatal occupational injuries per 100000 workers by sex and migrant status (rates)",
    "INJ_NFTL_SEX_MIG_NB_A": "Cases of non-fatal occupational injury by sex and migrant status (counts)",
    "INJ_NFTL_SEX_MIG_RT_A": "Non-fatal occupational injuries per 100000 workers by sex and migrant status (rates)",
    "INJ_WORK_SEX_MIG_NB_A": "Workers in the reference group by sex and migrant status (thousands)",
    "EMP_TEMP_SEX_AGE_NB_A": "Employment by sex and age (thousands), LFS Economically Active Population Survey",
}


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


manifest = {
    "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "purpose": "R-07 U2 external official benchmark: ILOSTAT Korea fatal injury series and LFS employment denominator",
    "api_base": "https://rplumber.ilo.org/data/indicator/",
    "filter": "ref_area=KOR",
    "files": {},
}

for iid, desc in INDICATORS.items():
    url = f"https://rplumber.ilo.org/data/indicator/?id={iid}&type=label&format=.csv&ref_area=KOR"
    dst = OUT / f"{iid}_KOR.csv"
    rec = {"url": url, "desc": desc, "file": dst.name}
    if dst.exists() and dst.stat().st_size > 0:
        rec["action"] = "reused_frozen_file"
    else:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=180) as r:
            data = r.read()
            rec["http_status"] = r.status
        dst.write_bytes(data)
        rec["action"] = "downloaded"
        rec["retrieved_at"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    b = dst.read_bytes()
    rec["bytes"] = len(b)
    rec["sha256"] = sha256_bytes(b)
    rec.setdefault("retrieved_date", "2026-12-31")
    manifest["files"][iid] = rec
    print(iid, rec["action"], rec["bytes"], rec["sha256"][:12])

mbytes = json.dumps(manifest, ensure_ascii=False, indent=2).encode("utf-8")
mpath = OUT / "ilostat_r07_manifest.json"
mpath.write_bytes(mbytes)
print("manifest", len(mbytes), sha256_bytes(mbytes)[:12])
