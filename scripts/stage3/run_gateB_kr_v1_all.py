# -*- coding: utf-8 -*-
"""Launch Gate B v1 independent review vendor calls in parallel for the round-027 Korea
work accident measurement audit (OEM Original research):
  deepseek  deepseek deepseek-v4-pro                 adversarial reviewer
  kimi      siliconflow Pro/moonshotai/Kimi-K2.6     independent adversarial reviewer
  glm       siliconflow zai-org/GLM-5.3              verification reviewer
  ling      siliconflow inclusionAI/Ling-flash-2.0   independent fast reviewer
  qwen      siliconflow Qwen/Qwen3.6-35B-A3B        independent adversarial reviewer"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
RUN = HERE / "run_gateB_vendor_kr.py"
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_kr_v1_prompt_deepseek.txt",
     "gateB_kr_v1_deepseek_raw.json", 64000, 2400),
    ("kimi", "siliconflow", "Pro/moonshotai/Kimi-K2.6", "gateB_kr_v1_prompt_kimi.txt",
     "gateB_kr_v1_kimi_raw.json", 16000, 2400),
    ("glm", "siliconflow", "zai-org/GLM-5.3", "gateB_kr_v1_prompt_glm.txt",
     "gateB_kr_v1_glm_raw.json", 32000, 2400),
    ("ling", "siliconflow", "inclusionAI/Ling-flash-2.0", "gateB_kr_v1_prompt_ling.txt",
     "gateB_kr_v1_ling_raw.json", 12000, 1500),
    ("qwen", "siliconflow", "Qwen/Qwen3.6-35B-A3B", "gateB_kr_v1_prompt_qwen.txt",
     "gateB_kr_v1_qwen_raw.json", 16000, 1800),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(STAGE3 / (f"gateB_kr_v1_{key}_run.log"), "w", encoding="utf-8")
    err = open(STAGE3 / (f"gateB_kr_v1_{key}_run.log.err"), "w", encoding="utf-8")
    p = subprocess.Popen([sys.executable, str(RUN), prov, model, str(HERE / pf), str(STAGE3 / out), str(mt), str(to),
                          "0.2"], stdout=log, stderr=err, cwd=str(STAGE3))
    procs.append((key, p, log, err))
    print("started", key, prov, model, flush=True)
for key, p, log, err in procs:
    rc = p.wait()
    log.close()
    err.close()
    print("done", key, "rc", rc, flush=True)
print("ALL DONE", flush=True)

