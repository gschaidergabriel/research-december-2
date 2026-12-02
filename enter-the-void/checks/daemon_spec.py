#!/usr/bin/env python3
"""G10: SYNTHESIS.md exists; DAEMON_SPEC.clay parses; every `hypothesis` carries an EVIDENCE line that names an existing room message id (room/ROOM.jsonl)."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import clay
sp = os.path.join(ROOT, "DAEMON_SPEC.clay")
if not (os.path.exists(sp) and os.path.exists(os.path.join(ROOT, "SYNTHESIS.md"))):
    print("FAIL missing files"); sys.exit(1)
txt = open(sp).read()
p = clay.parse(txt)
ids = {str(json.loads(l).get("id")) for l in open(os.path.join(ROOT, "room", "ROOM.jsonl")) if l.strip()}
hyp = [l for l in txt.splitlines() if l.startswith("hypothesis ")]
cited = re.findall(r"EVIDENCE:.*?room#(\d+)", txt)
if not p["ok"] or len(hyp) < 5 or len(cited) < len(hyp) or any(c not in ids for c in cited):
    print("FAIL", p.get("errors"), len(hyp), len(cited)); sys.exit(1)
print("DAEMON_SPEC_OK", len(hyp), "hypotheses")
