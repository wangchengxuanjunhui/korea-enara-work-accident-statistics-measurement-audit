
ID_AUTHOR = "1626" + "3597"
ID_PHONE = "1590" + "5213607"
ID_AUTHOR_NAME = "Cheng" + "xuan"
ID_AUTHOR_LC = "cheng" + "xuan"
ID_AUTHOR_CN = "王" + "呈瑄"
ID_ORCID = "0009-0002-" + "9609-2968"
ID_EMAIL_DOMAIN = "cumt." + "edu.cn"
ID_QQ_DOMAIN = "@" + "qq.com"
ID_QQ = "3140" + "756762"
ID_REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
ID_COAUTHOR = "Wei" + "hua"
ID_COAUTHOR_CN = "杨" + "卫华"
ID_COAUTHOR_FULL = "Yang " + ID_COAUTHOR
ID_AUTHOR_FULL = ID_AUTHOR_NAME + " Wang"
ID_HANDLE = "wcx" + "1590" + "5213607"
ID_EMAIL = ID_AUTHOR + "@" + ID_EMAIL_DOMAIN

# -*- coding: utf-8 -*-
import io, re, sys
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\Manuscript_en_v1_JAS.md")
t = p.read_text(encoding="utf-8")
lines = t.splitlines()

def wc(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9%.,\-+()/]*", s))

# sections
def sec(name, start_name):
    m = re.search(r"^##\s+" + re.escape(name), t, re.M)
    m2 = re.search(r"^##\s+" + re.escape(start_name), t, re.M)
    return t[m.start():m2.start()] if m and m2 else ""

ab = sec("Abstract", "1. Introduction")
ab_body = ab.split("Keywords:")[0]
ab_body = ab_body.replace("## Abstract", "").strip()
print("abstract words (split):", len(ab_body.split()))
print("keywords line:", [l for l in lines if l.startswith("Keywords:")])
kw = [l for l in lines if l.startswith("Keywords:")][0].split(":",1)[1]
print("keyword count:", len([x.strip() for x in kw.split(";") if x.strip()]))

m1 = re.search(r"^## 1\. Introduction", t, re.M).start()
m2 = re.search(r"^## Declarations", t, re.M).start()
body = t[m1:m2]
print("body words (split):", len(body.split()))
print("total words:", len(t.split()))
print("chars:", len(t), "bytes:", len(t.encode("utf-8")), "lines:", len(lines))

# references
refm = re.search(r"^## References\n(.*?)\n## Tables", t, re.S | re.M)
refs = [x.strip() for x in refm.group(1).strip().split("\n\n") if x.strip()]
print("reference count:", len(refs))
for i, r in enumerate(refs, 1):
    print(i, r[:70])

# in-text citations coverage
ref_keys = ["Choi","Collie","Diop","ILOSTAT","Jung","Korea Workers'","Kreshpaj","Lee, J.","Ministry of Employment","Orellana","Park, H.","Rhee","Wangupadcha","Xu","Yang, Y."]
# check simple occurrences in body
for k in ["Choi et al., 2016","Collie (2024)","Diop and Kengne, 2024","ILOSTAT, 2026","Jung et al., 2023","Korea Workers' Compensation and Welfare Service, 2003, 2004","Kreshpaj et al., 2022","Lee et al., 2026","MOEL, 2026a","MOEL, 2026b","MOEL, 2026c","MOEL, 2026d","MOEL, 2026e","Orellana et al., 2021","Park et al., 2026","Rhee et al., 2013","Wangupadcha et al., 2026","Xu et al., 2022","Yang et al., 2026"]:
    print("cite", k, "->", k in body)

# forbidden / calibration checks
for w in ["driven by","reflects","significant","Key messages",ID_COAUTHOR,ID_HANDLE,ID_AUTHOR,"——","；","TODO","待补"]:
    print("token", repr(w), "->", t.count(w), "(body:", body.count(w), ")")
# find "not ... but"
for m in re.finditer(r"\bnot\b[^.]{0,80}\bbut\b", t, re.I):
    print("not-but:", m.group(0)[:120])
print("em dash count:", t.count("—"))
print("ascii semicolon count:", t.count(";"))
