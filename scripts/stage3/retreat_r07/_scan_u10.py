import os, re, sys

root = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
dirs = [
    os.path.join(root, "阶段3-B-韩国工作事故统计测量审计"),
    os.path.join(root, "_src", "round027_korea", "stage3", "retreat_r07"),
]
pat = re.compile(r"nw_se|Newey|HAC|11\.26|12\.94|-?8\.31|6\.44|-?7\.88|4\.58|-?11\.32|-?6\.31|5\.04|-?11\.53|29\.39|four of five|four series", re.I)
only = sys.argv[1:]
for d in dirs:
    for f in sorted(os.listdir(d)):
        if not f.endswith((".py", ".md", ".json", ".txt")):
            continue
        if only and not any(o in f for o in only):
            continue
        p = os.path.join(d, f)
        try:
            s = open(p, encoding="utf-8").read()
        except Exception:
            continue
        hits = [(i + 1, l) for i, l in enumerate(s.splitlines()) if pat.search(l)]
        if hits:
            print("FILE", f, len(hits))
            for i, l in hits[:20]:
                print("  ", i, l.strip()[:220])
