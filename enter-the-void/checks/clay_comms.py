#!/usr/bin/env python3
"""G9: the expert-to-expert messages of the real run are ClayCode and parse (>= 90 percent)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import clay
f = os.path.join(ROOT, "room", "ROOM.jsonl")
msgs = [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []
msgs = [m for m in msgs if m.get("kind") in ("clay", "clay_invalid") and str(m.get("from", ""))[:2].isdigit() and m.get("from") != "19-replication"]
ok = sum(1 for m in msgs if clay.parse(m.get("clay", ""))["ok"])
if len(msgs) < 200 or ok / len(msgs) < 0.9:
    print("FAIL", ok, "of", len(msgs)); sys.exit(1)
print("CLAY_COMMS_OK", ok, "of", len(msgs))
