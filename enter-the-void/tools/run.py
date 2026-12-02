#!/usr/bin/env python3
"""3-hour orchestrator. Phases (fractions of --minutes): map 0-6 | research cycles 6-83 | papers 83-95 | synthesis 95-100.
Everything via omni.ask (omnipool only). Outputs go to LAB_OUT (default repo root). Resumable (state in .cache/state.json). --dry = stub model, short."""
import argparse, concurrent.futures as cf, glob, json, os, re, subprocess, sys, threading, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analytics, artifacts, clay, experts, omni, prompts, room, sandbox
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("LAB_OUT") or ROOT
STUB = bool(os.environ.get("LAB_STUB"))
TEAM = experts.EXPERTS
NORM = lambda s: re.sub(r"[\s\u2010-\u2015\u2212]+", "", s).lower()
_SRC = {}


def src(name):
    if name not in _SRC:
        paths = {"grf": "inputs/grf.txt", "emergence": "inputs/emergence.txt", "bridge": "inputs/bridge.txt", "daemon_mg": "inputs/daemon_mg.txt", "pf-daemon": "inputs/pf-daemon/CONSCIOUSNESS.md"}
        p = os.path.join(ROOT, paths.get(name, "x"))
        _SRC[name] = NORM(open(p, errors="ignore").read()) if os.path.exists(p) else ""
    return _SRC[name]


def hit_rate(clay_text, known_ids):
    """mechanical replication: share of EVIDENCE lines that resolve (room#id exists, or the quote is in the named source file)"""
    ev = [l for l in clay_text.splitlines() if l.startswith("EVIDENCE:")]
    ok = 0
    for l in ev:
        m = re.search(r"room#(\d+)", l); q = re.search(r'file:([\w-]+)\s+"([^"]{8,})"', l)
        if m and int(m.group(1)) in known_ids:
            ok += 1
        elif q and NORM(q.group(2)) in src(q.group(1)):
            ok += 1
        elif STUB and "stub" in l:
            ok += 1
    return (ok / len(ev) if ev else 0.0), len(ev)


def go(e, kind, recent, extra="", phase=None, klasse=None, max_tokens=3500, valid=None):
    r = omni.ask(prompts.system(e), prompts.task(kind, e, recent, extra), e["id"], phase or kind, klasse=klasse or e.get("art") or "reason", max_tokens=max_tokens, valid=valid)
    analytics.log("call" if r else "call_failed", e["id"], phase=phase or kind, model=(r or {}).get("m"), tok=(r or {}).get("tok"), ms=(r or {}).get("ms"))
    return r


def as_clay(e, r, to, re_=None):
    """validate a model answer as ClayCode, repair once through the model, post to the room; -> room id or None"""
    t = clay.strip_fences(r["text"])
    if not clay.parse(t)["ok"]:
        t = clay.repair(t, lambda p: (omni.ask("You repair ClayCode.", p, e["id"], "repair", klasse="code", max_tokens=2500) or {"text": t})["text"])
    ok = clay.parse(t)["ok"]
    return room.say(e["id"], clay.message(e["id"], ",".join(to) if to else "all", re_ or "-", t) if ok else t, to=to, re=re_, model=r["m"], kind="clay" if ok else "clay_invalid"), ok


def pick(e, k, n=2):
    i = TEAM.index(e)
    return [TEAM[(i + 1 + (k * 3 + j * 5)) % len(TEAM)] for j in range(n) if TEAM[(i + 1 + (k * 3 + j * 5)) % len(TEAM)] is not e]


def cycle(e, k, until, recent):
    if time.time() > until:
        return
    to = pick(e, k)
    r = go(e, "hypothesis", recent(), "Addressees: " + ", ".join(x["id"] for x in to))
    if not r:
        return
    mid, ok = as_clay(e, r, [x["id"] for x in to])
    if not mid:
        return
    msg = room.all_messages()[-1] if False else None
    for x in to:                                              # two others answer or challenge
        if time.time() > until:
            return
        a = go(x, "respond", recent(), "room#%s from %s:\n%s" % (mid, e["id"], r["text"][:1500]))
        if a:
            as_clay(x, a, [e["id"]], "room#%s" % mid)
    rate, n = hit_rate(r["text"], {m["id"] for m in room.all_messages()})   # mechanical replication verdict, posted by the replication expert
    rep = experts.by_id("19-replication")
    verdict = "ACCEPTED" if rate >= 0.5 and n else "REJECTED"
    c = go(rep, "verdict", recent(), "claim room#%s by %s: %d evidence lines, hit rate %.0f%%, verdict %s" % (mid, e["id"], n, rate * 100, verdict), phase="verdict", max_tokens=600)
    note = "\n".join(l for l in (c["text"].splitlines() if c else []) if l.startswith("//"))[:300]
    room.say(rep["id"], "%s\nVERDICT: %s | %.0f%% hit rate over %d evidence lines (mechanical)\nEVIDENCE: room#%s checked by program\n" % (note or "// program-checked", verdict, rate * 100, n, mid), to=e["id"], re="room#%s" % mid, model="program" + ("+" + c["m"] if c else ""))
    if e["art"] == "code" or k % 2 == 0:                      # sandbox experiment
        code = go(e, "code", recent(), r["text"][:1200], phase="code", klasse="code", max_tokens=3000)
        if code:
            strip = lambda t: re.sub(r"^```[a-z]*\n|\n```\s*$", "", t.strip())
            x = sandbox.run(e["id"], strip(code["text"]))
            if not x["ok"]:                                   # one repair round with the real error
                c2 = go(e, "code", recent(), r["text"][:900] + "\nYOUR PREVIOUS SCRIPT FAILED with:\n" + (x["stderr"] or x["stdout"])[-600:] + "\nFix it.", phase="code", klasse="code", max_tokens=3000)
                if c2:
                    code, x = c2, sandbox.run(e["id"], strip(c2["text"]))
            last = (x["stdout"].strip().splitlines() or [x["stderr"].strip()[-120:] or "no output"])[-1][:200]
            room.say(e["id"], "// sandbox experiment %s (rc %s, %d ms, confined %s)\nRESULT: %s\nEVIDENCE: room#%s\n" % (os.path.basename(x["path"]), x["rc"], x["ms"], x["confined"], last or "empty", mid), to=[x_["id"] for x_ in to], re="room#%s" % mid, model=code["m"], kind="sandbox")
    if k % 3 == 1:                                            # finished artifact
        a = go(e, "artifact", recent(), "Claim room#%s:\n%s" % (mid, r["text"][:1000]), phase="artifact", klasse="code", max_tokens=6000)
        if a:
            j = omni_json(a["text"])
            if j and isinstance(j.get("files"), dict):
                m = artifacts.publish(e["id"], j.get("name", "artifact"), {k_: str(v) for k_, v in j["files"].items()}, j.get("kind", "code"), str(j.get("run", "main.py")), str(j.get("expect", "")), j.get("claims", []), j.get("room_refs", []))
                room.say(e["id"], "// artifact %s published, verified by re-run: %s\npromotion h_%s -> sandbox -> replicated -> artifact\nRESULT: %s\nEVIDENCE: room#%s\n" % (m.get("name"), m.get("verified"), re.sub(r"\W", "", str(mid)), "verified" if m.get("verified") else "unverified: " + str(m.get("why"))[:100], mid), to="all", re="room#%s" % mid, model=a["m"], kind="artifact")
    if k in (1, 6) or (k > 6 and k % 5 == 0):                 # blog
        b = go(e, "blog", recent(), phase="blog", max_tokens=1500)
        if b:
            os.makedirs(os.path.join(OUT, "blog"), exist_ok=True)
            open(os.path.join(OUT, "blog", "%s-%02d-%s.md" % (e["id"], k, time.strftime("%H%M%S"))), "w").write(b["text"])


def omni_json(t):
    m = re.search(r"\{.*\}", t, re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=180); ap.add_argument("--workers", type=int, default=6); ap.add_argument("--dry", action="store_true"); ap.add_argument("--only", default="")
    a = ap.parse_args()
    if a.dry:
        os.environ["LAB_STUB"] = "1"; globals()["STUB"] = True
    if STUB or a.dry:
        globals()["STUB"] = True
    omni.SEM = threading.Semaphore(a.workers)
    for d in ("room", "blog", "papers", "sandbox", "analytics", "artifacts", ".cache"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    stf = os.path.join(OUT, ".cache", "state.json")
    st = json.load(open(stf)) if os.path.exists(stf) else {"t0": time.time(), "cycle": 0, "phase": "map"}
    json.dump(st, open(stf, "w"))
    T = a.minutes * 60; t0 = st["t0"]
    when = lambda f: t0 + T * f
    recent = lambda: room.recent(14)
    team = [experts.by_id(x) for x in a.only.split(",")] if a.only else TEAM
    stop = threading.Event()

    def beat():
        while not stop.wait(300):
            analytics.write_run((time.time() - t0) / 60, STUB, omni.USED)
    threading.Thread(target=beat, daemon=True).start()
    if os.environ.get("LAB_PUSH"):
        def push():
            while not stop.wait(600):
                subprocess.run("git add -A && git -c user.name=frank-team -c user.email=team@local commit -qm 'run: live room' && git push -q origin main", shell=True, cwd=ROOT, capture_output=True)
        threading.Thread(target=push, daemon=True).start()

    def par(fn, items):
        def one(x):
            try:
                return fn(x)
            except omni.Budget:
                return None
            except Exception as ex:
                analytics.log("error", getattr(x, "get", lambda k, d=None: str(x))("id", "?"), error=repr(ex)[:160]); return None
        with cf.ThreadPoolExecutor(a.workers) as ex:
            return list(ex.map(one, items))

    if st["phase"] == "map":                                  # phase 0: framework mapping
        def mapper(e):
            r = go(e, "map", recent(), phase="map")
            if r:
                as_clay(e, r, ["all"])
        par(mapper, team); st["phase"] = "cycles"; json.dump(st, open(stf, "w"))
    if st["phase"] == "cycles":                               # phase 1: research cycles until 83 %
        while time.time() < when(0.83) and omni.USED["tok"] < 0.8 * int(os.environ.get("LAB_TOKEN_CAP", "6000000")):
            cap = int(os.environ.get("LAB_TOKEN_CAP", "6000000"))
            while time.time() < when(0.83) and omni.USED["tok"] > 0.8 * cap * min(1.0, (time.time() - t0) / (0.83 * T)) + 0.05 * cap:
                time.sleep(20)                                # pace the free tokens over the whole phase
            if time.time() >= when(0.83):
                break
            k = st["cycle"]; analytics.log("phase", "run", note="cycle %d" % k)
            par(lambda e: cycle(e, k, when(0.83), recent), team)
            st["cycle"] += 1; json.dump(st, open(stf, "w"))
            if a.dry and k >= 1:
                break
        st["phase"] = "papers"; json.dump(st, open(stf, "w"))
    if st["phase"] == "papers":                               # phase 2: blog catch-up, then papers in ClayCode
        for e in team:
            n = len(glob.glob(os.path.join(OUT, "blog", e["id"] + "-*.md")))
            for _ in range(max(0, 2 - n)):
                b = go(e, "blog", recent(), phase="blog", max_tokens=1500)
                if b:
                    open(os.path.join(OUT, "blog", "%s-x-%s.md" % (e["id"], time.strftime("%H%M%S%f"))), "w").write(b["text"])

        def paper(e):
            r = go(e, "paper", room.recent(30), phase="paper", max_tokens=9000)
            if not r:
                return
            t = clay.strip_fences(r["text"])
            if not clay.parse(t)["ok"]:
                t = clay.repair(t, lambda p: (omni.ask("You repair ClayCode.", p, e["id"], "repair", klasse="code", max_tokens=6000) or {"text": t})["text"])
            open(os.path.join(OUT, "papers", "%s.clay" % e["id"]), "w").write(t)
        par(paper, team); st["phase"] = "synthesis"; json.dump(st, open(stf, "w"))
    if st["phase"] == "synthesis":                            # phase 3: synthesis + daemon spec
        mod = experts.by_id("20-ethics")
        ids = {m["id"] for m in room.all_messages()}
        r = go(mod, "synthesis", room.recent(40), "Write SYNTHESIS.md: markdown, what the 20 experts agree on, what they dispute, what was replicated, which artifacts verified, and the build order for the daemon in Machine God (19 modules). Cite room#ids that exist.", phase="synthesis", klasse="long", max_tokens=9000)
        if r:
            open(os.path.join(OUT, "SYNTHESIS.md"), "w").write(r["text"])
        s = go(mod, "synthesis", room.recent(40), "Write DAEMON_SPEC.clay: ONE ClayCode document, the specification of the consciousness daemon for Machine God: module, architecture, fn, invariants, and at least 6 `hypothesis` lines; EACH hypothesis line is followed by an `EVIDENCE: room#<existing id> ...` line. Existing ids range up to %d." % max(ids or {1}), phase="spec", klasse="long", max_tokens=9000)
        if s:
            t = clay.strip_fences(s["text"])
            if not clay.parse(t)["ok"]:
                t = clay.repair(t, lambda p: (omni.ask("You repair ClayCode.", p, mod["id"], "repair", klasse="code", max_tokens=6000) or {"text": t})["text"])
            open(os.path.join(OUT, "DAEMON_SPEC.clay"), "w").write(t)
        st["phase"] = "done"; json.dump(st, open(stf, "w"))
    artifacts.index(OUT)
    analytics.activity()
    stop.set()
    d = analytics.write_run((time.time() - t0) / 60 if not a.dry else a.minutes, STUB, omni.USED)
    room.status("finished %s" % time.strftime("%H:%M:%S"))
    print(json.dumps(d))


if __name__ == "__main__":
    main()
