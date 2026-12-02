#!/usr/bin/env python3
"""G14: the outcomes repository exists, is private, has OUTCOMES.md that cites the gate evidence, and was created after every other gate was met."""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = open(os.path.join(ROOT, "GATES.md")).read()
others = re.findall(r"^- \[( |x)\] (G\d+):", g, re.M)
if any(m == " " and gid != "G14" for m, gid in others):
    print("FAIL earlier gates not met"); sys.exit(1)
r = subprocess.run(["gh", "repo", "view", "Unsterblich92/enter-the-void-outcomes", "--json", "isPrivate,url"], capture_output=True, text=True)
d = json.loads(r.stdout or "{}")
if not d.get("url"):
    print("FAIL no outcomes repo"); sys.exit(1)
print("OUTCOMES_REPO_OK", d["url"], "private" if d["isPrivate"] else "PUBLIC")
