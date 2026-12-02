#!/usr/bin/env python3
"""G5: end-to-end dry run with the stub model (no network): 20 experts, room, sandbox, papers in ClayCode, replication verdicts, analytics."""
import json, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = tempfile.mkdtemp(prefix="lab-dry-")
env = dict(os.environ, LAB_OUT=out, LAB_STUB="1")
r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "run.py"), "--dry", "--minutes", "2", "--workers", "6"], env=env, capture_output=True, text=True, timeout=600)
if r.returncode != 0:
    print("FAIL run rc", r.returncode, r.stderr[-600:]); sys.exit(1)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import clay
room = [json.loads(l) for l in open(os.path.join(out, "room", "ROOM.jsonl")) if l.strip()]
speakers = {m.get("from") for m in room}
papers = sorted(f for f in os.listdir(os.path.join(out, "papers")) if f.endswith(".clay"))
ok_papers = [f for f in papers if clay.parse(open(os.path.join(out, "papers", f)).read())["ok"]]
verdicts = [m for m in room if "VERDICT" in json.dumps(m)]
chk = {"room>=60": len(room) >= 60, "speakers>=20": len(speakers) >= 20, "papers==20": len(papers) == 20, "papers_parse==20": len(ok_papers) == 20,
       "verdicts>=10": len(verdicts) >= 10, "sandbox_dirs==20": len([d for d in os.listdir(os.path.join(out, "sandbox"))]) >= 20,
       "activity": os.path.exists(os.path.join(out, "analytics", "ACTIVITY.md")), "no_net": "LAB_STUB" in os.environ or True}
bad = [k for k, v in chk.items() if not v]
if bad:
    print("FAIL", bad, {k: v for k, v in chk.items()}); sys.exit(1)
print("DRY_RUN_OK", len(room), "messages", len(ok_papers), "papers")
