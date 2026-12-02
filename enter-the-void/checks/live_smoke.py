#!/usr/bin/env python3
"""G7: at least 15 of 20 experts get a real reply through the omnipool (one tiny call each, free models)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import experts, omni
ok = 0
for e in experts.EXPERTS:
    try:
        r = omni.ask("You are a health probe.", "Reply with exactly: OK", who=e["id"], phase="smoke", max_tokens=40)
        ok += bool(r and "ok" in r["text"].lower())
    except Exception as ex:
        print("expert", e["id"], type(ex).__name__)
if ok < 15:
    print("FAIL", ok, "of", len(experts.EXPERTS)); sys.exit(1)
print("SMOKE_OK", ok)
