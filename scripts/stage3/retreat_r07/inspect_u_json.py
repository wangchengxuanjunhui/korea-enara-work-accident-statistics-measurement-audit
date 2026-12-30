import json, pathlib, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
base = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
for name in ["upgrade_U1_framework_JAS.json","upgrade_U2_external_benchmark_JAS.json","upgrade_U3_uncertainty_robustness_JAS.json","upgrade_U4_claim_calibration_JAS.json"]:
    d = json.loads((base/name).read_text(encoding="utf-8"))
    print("==", name, "top keys:", list(d.keys()) if isinstance(d, dict) else type(d))
    if isinstance(d, dict):
        for k,v in d.items():
            if isinstance(v, dict):
                print("  ", k, "->", list(v.keys())[:25])
            elif isinstance(v, list):
                print("  ", k, "list len", len(v), "item keys", list(v[0].keys())[:10] if v and isinstance(v[0],dict) else type(v[0]).__name__ if v else None)
            else:
                print("  ", k, "=", str(v)[:120])
