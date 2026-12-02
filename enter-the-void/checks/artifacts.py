#!/usr/bin/env python3
"""G15: finished artifacts: at least 20 verified artifacts from at least 12 different experts; every manifest hash matches and its run command passes again."""
import hashlib, json, os, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import sandbox
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok, who, bad = 0, set(), []
for mf in glob.glob(os.path.join(ROOT, "artifacts", "*", "*", "MANIFEST.json")):
    d = os.path.dirname(mf); m = json.load(open(mf))
    try:
        for f in m["files"]:
            if hashlib.sha256(open(os.path.join(d, f["path"]), "rb").read()).hexdigest() != f["sha256"]:
                raise ValueError("hash " + f["path"])
        r = sandbox.run_dir(d, m["run"].split()[-1], timeout=120)
        if not r["ok"] or m["expect"] not in r["stdout"]:
            raise ValueError("run")
        ok += 1; who.add(m["expert"])
    except Exception as e:
        bad.append((mf, str(e)[:40]))
if ok < 20 or len(who) < 12:
    print("FAIL verified", ok, "experts", len(who), bad[:5]); sys.exit(1)
print("ARTIFACTS_OK", ok, "artifacts from", len(who), "experts")
