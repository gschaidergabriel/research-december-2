#!/usr/bin/env python3
"""G8: the real run: >= 170 min wall clock, 20 experts, room, blog, 20 parsed papers, replication verdicts, token use recorded."""
import json, os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import clay
st = json.load(open(os.path.join(ROOT, "analytics", "run.json"))) if os.path.exists(os.path.join(ROOT, "analytics", "run.json")) else {}
room = [json.loads(l) for l in open(os.path.join(ROOT, "room", "ROOM.jsonl")) if l.strip()] if os.path.exists(os.path.join(ROOT, "room", "ROOM.jsonl")) else []
papers = glob.glob(os.path.join(ROOT, "papers", "*.clay"))
good = [p for p in papers if clay.parse(open(p).read())["ok"]]
chk = {"minutes>=170": st.get("minutes", 0) >= 170, "mode_live": st.get("stub") is False, "experts==20": len({m.get("from") for m in room if str(m.get("from", "")).strip()}) >= 20,
       "room>=400": len(room) >= 400, "blog>=40": len(glob.glob(os.path.join(ROOT, "blog", "*.md"))) >= 40, "papers==20": len(good) == 20,
       "verdicts>=20": sum(1 for m in room if "VERDICT" in json.dumps(m)) >= 20, "tokens_recorded": st.get("tokens", 0) > 0}
bad = [k for k, v in chk.items() if not v]
if bad:
    print("FAIL", bad, st); sys.exit(1)
print("RUN_3H_OK", st["minutes"], "min", st["tokens"], "tokens")
