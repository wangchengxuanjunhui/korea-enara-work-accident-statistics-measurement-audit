# -*- coding: utf-8 -*-
import hashlib
import os

S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计"
for f in ["对抗自审_JAS_v1.2_20261231.md", "gateB_kr_v1_2_JAS_meta.json",
          "gateB_kr_v1_2_JAS_deepseek_text.txt", "gateB_kr_v1_2_JAS_glm_text.txt",
          "gateB_kr_v1_2_JAS_seed_text.txt", "Manuscript_en_v1_2_JAS.md",
          "论证链自检.md", "AI使用记录.md"]:
    p = os.path.join(S3, f)
    b = open(p, "rb").read()
    t = b.decode("utf-8")
    print(f, "bytes", len(b), "chars", len(t), "lines", len(t.split("\n")), "sha", hashlib.sha256(b).hexdigest()[:16])
