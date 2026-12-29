# -*- coding: utf-8 -*-
"""Collect Gate B v2 vendor replies for the round-027 Korea audit into text files and meta JSON."""
import hashlib, json
from pathlib import Path
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
KEYS = ["deepseek", "glm", "seed", "kimi"]
LABELS = {
    "deepseek": "deepseek-v4-pro (DeepSeek, adversarial re-review)",
    "glm": "GLM-5.3 via SiliconFlow (Zhipu, verification re-review)",
    "seed": "Seed-OSS-36B-Instruct via SiliconFlow (ByteDance, new vendor independent adversarial)",
    "kimi": "Kimi-K2.6 via SiliconFlow (Moonshot, independent adversarial re-review)",
}
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
meta = {}
for key in KEYS:
    raw = STAGE3 / f"gateB_kr_v2_{key}_raw.json"
    if not raw.exists():
        meta[key] = {"ok": False, "error": "raw file missing"}; print(key, "MISSING raw"); continue
    d = json.loads(raw.read_text(encoding="utf-8"))
    ok = bool(d.get("ok")); text = d.get("text") or ""
    text_file = STAGE3 / f"gateB_kr_v2_{key}_text.txt"
    if ok and text: text_file.write_text(text, encoding="utf-8", newline="\n")
    item = {"label": LABELS[key], "provider": d.get("provider"), "model": d.get("model"), "ok": ok,
            "finish_reason": d.get("finish_reason"), "elapsed_sec": d.get("elapsed_sec"),
            "requested_at": d.get("requested_at"), "usage": d.get("usage"), "error": d.get("error"),
            "text_file": text_file.name if (ok and text) else None, "text_chars": len(text),
            "text_bytes": len(text.encode("utf-8")),
            "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest() if text else None,
            "text_lines": len(text.splitlines()) if text else 0, "prompt_file": d.get("prompt_file"),
            "prompt_chars": d.get("prompt_chars"), "prompt_sha256": d.get("prompt_sha256"),
            "raw_file": raw.name, "raw_bytes": raw.stat().st_size, "raw_sha256": sha(raw)}
    meta[key] = item
    print(key, "ok" if ok else "FAIL", d.get("model"), "chars", len(text), "elapsed", d.get("elapsed_sec"), "finish", d.get("finish_reason"), "err", (d.get("error") or "")[:120])
(STAGE3 / "gateB_kr_v2_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
print("saved meta")
