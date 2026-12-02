#!/usr/bin/env python3
"""G2: the harness reaches models only through the omnipool (127.0.0.1:8799). No provider URL, no key literal, no mund_route, no local model runner."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAD = ["mund_route", "integrate.api.nvidia", "api.openai.com", "api.anthropic.com", "groq.com", "openrouter.ai", "generativelanguage", "ollama", "llama.cpp", "llama_cpp",
       "keys.env", "GROQ_", "NVIDIA_API", "OPENROUTER_", "sk-ant", "nvapi-", "gsk_", "import openai", "import anthropic", "import litellm"]
bad = []
for d, _, fs in os.walk(os.path.join(ROOT, "tools")):
    for f in fs:
        if f.endswith(".py"):
            s = open(os.path.join(d, f), errors="ignore").read()
            for b in BAD:
                if b in s:
                    bad.append((os.path.relpath(os.path.join(d, f), ROOT), b))
if not os.path.exists(os.path.join(ROOT, "tools", "omni.py")):
    bad.append(("tools/omni.py", "missing"))
else:
    s = open(os.path.join(ROOT, "tools", "omni.py")).read()
    if "8799" not in s or "/v1/messages" not in s or "/api/waehle" not in s:
        bad.append(("tools/omni.py", "does not talk to the omnipool (8799, /api/waehle, /v1/messages)"))
if bad:
    print("FAIL", bad[:10]); sys.exit(1)
print("OMNI_ONLY_OK")
