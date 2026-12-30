# -*- coding: utf-8 -*-
"""Launch Gate B v1.2 re-review calls for the rejection-handling lane R-07
(Korea work accident statistics measurement audit, Journal of Applied Statistics
Manuscript_en_v1_2_JAS.md) in parallel across three different vendors:
- deepseek (DeepSeek deepseek-v4-pro; main adversarial + verification)
- glm      (Zhipu GLM-5.3 via SiliconFlow; verification + adversarial)
- seed     (ByteDance Seed-OSS-36B-Instruct via SiliconFlow; new vendor, independent)
"""
import subprocess
import sys
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07")
RUN = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\run_gateB_vendor_cz.py")
SPECS = [
    ("deepseek", RUN, "deepseek", "deepseek-v4-pro", "gateB_kr_v1_2_JAS_prompt_deepseek.txt",
     "gateB_kr_v1_2_JAS_deepseek_raw.json", 32000, 2400),
    ("glm", RUN, "siliconflow", "zai-org/GLM-5.3", "gateB_kr_v1_2_JAS_prompt_glm.txt",
     "gateB_kr_v1_2_JAS_glm_raw.json", 32000, 2400),
    ("seed", RUN, "siliconflow", "ByteDance-Seed/Seed-OSS-36B-Instruct", "gateB_kr_v1_2_JAS_prompt_seed.txt",
     "gateB_kr_v1_2_JAS_seed_raw.json", 16000, 1200),
]
procs = []
for key, run_script, prov, model, pf, out, mt, to in SPECS:
    log = open(SRC / ("gateB_kr_v1_2_JAS_%s_run.log" % key), "w", encoding="utf-8")
    p = subprocess.Popen(
        [sys.executable, str(run_script), prov, model,
         str(STAGE3 / pf), str(STAGE3 / out), str(mt), str(to), "0.2"],
        stdout=log, stderr=subprocess.STDOUT, cwd=str(STAGE3))
    procs.append((key, p, log))
    print("started", key, prov, model, flush=True)
for key, p, log in procs:
    rc = p.wait()
    log.close()
    print("done", key, "rc", rc, flush=True)
print("ALL DONE", flush=True)
