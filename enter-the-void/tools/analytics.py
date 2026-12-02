"""run analytics: events.jsonl (append), run.json (every 5 min + end), ACTIVITY.md (summary). Output dir = LAB_OUT or repo root."""
import collections, json, os, threading, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_L = threading.Lock()


def D():
    d = os.path.join(os.environ.get("LAB_OUT") or ROOT, "analytics"); os.makedirs(d, exist_ok=True); return d


def log(event, who="", **f):
    with _L, open(os.path.join(D(), "events.jsonl"), "a") as fh:
        fh.write(json.dumps(dict(ts=time.strftime("%H:%M:%S"), event=event, who=who, **f), ensure_ascii=False) + "\n")


def write_run(minutes, stub, used, extra=None):
    d = dict(minutes=round(minutes, 1), stub=bool(stub), tokens=used["tok"], calls=used["calls"], fail=used["fail"], **(extra or {}))
    json.dump(d, open(os.path.join(D(), "run.json"), "w"))
    return d


def activity():
    ev = [json.loads(l) for l in open(os.path.join(D(), "events.jsonl")) if l.strip()] if os.path.exists(os.path.join(D(), "events.jsonl")) else []
    c, per = collections.Counter(e["event"] for e in ev), collections.Counter(e["who"] for e in ev if e["event"] == "call")
    models = collections.Counter(e.get("model") for e in ev if e["event"] == "call")
    rows = ["# Activity", "", "events: %s" % dict(c), "", "## calls per expert"] + ["- %s: %d" % kv for kv in sorted(per.items())] + ["", "## calls per model"] + ["- %s: %d" % kv for kv in models.most_common()]
    open(os.path.join(D(), "ACTIVITY.md"), "w").write("\n".join(rows) + "\n")
