#!/usr/bin/env python3
"""G11: Machine God's consciousness-daemon module passes its standalone tests and holds no provider URL / key."""
import json, os, subprocess, sys
M = os.path.expanduser("~/repos/github_all/entityos-mgd/guest/opt/mgd")
t, m = os.path.join(M, "test_mgd_cdaemon.py"), os.path.join(M, "mgd_cdaemon.py")
if not (os.path.exists(t) and os.path.exists(m)):
    print("FAIL missing module or tests"); sys.exit(1)
src = open(m).read().lower()
for b in ("integrate.api.nvidia", "api.openai", "api.anthropic", "groq.com", "openrouter.ai", "ollama", "keys.env", "sk-ant", "nvapi-"):
    if b in src:
        print("FAIL provider/key literal", b); sys.exit(1)
r = subprocess.run([sys.executable, t], capture_output=True, text=True, timeout=300)
res = json.loads(r.stdout.strip().splitlines()[-1])
fails = [k for k, v in res.items() if v[0] != "PASS"]
if r.returncode != 0 or fails or len(res) < 12:
    print("FAIL", fails, len(res)); sys.exit(1)
print("MGD_UNIT_OK", len(res))
