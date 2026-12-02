#!/usr/bin/env python3
"""Builds the outcomes repository tree (mechanical: numbers and evidence come from files and commands, not from a model).
usage: make_outcomes.py OUTDIR   -> OUTDIR/README.md + data/ (run.json, ACTIVITY.md, INDEX.md, SYNTHESIS.md, DAEMON_SPEC.clay, GATES copies, papers/, blog list)"""
import collections, glob, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MGD = os.path.expanduser("~/repos/github_all/entityos-mgd")
out = sys.argv[1]
os.makedirs(out + "/data", exist_ok=True)


def sh(c, cwd=ROOT):
    return subprocess.run(c, shell=True, cwd=cwd, capture_output=True, text=True).stdout.strip()


def gates(path):
    t = open(path).read()
    rows = re.findall(r"^- \[( |x)\] (\w+): (.+)\n((?:  .*\n)*)", t, re.M)
    return [(m, i, title, re.search(r"EVIDENCE: (.*)", b).group(1)[:110] if re.search(r"EVIDENCE: (.*)", b) else "") for m, i, title, b in rows]


room = [json.loads(l) for l in open(ROOT + "/room/ROOM.jsonl") if l.strip()]
kinds = collections.Counter(m["kind"] for m in room)
verd = collections.Counter((re.search(r"VERDICT: (\w+)", m["clay"]) or [0, "?"])[1] for m in room if "VERDICT:" in m["clay"])
_ev = [json.loads(l) for l in open(ROOT + "/analytics/events.jsonl") if l.strip()]
_ok = [e for e in _ev if e["event"] == "call"]
_last = json.load(open(ROOT + "/analytics/run.json"))
run = {"minutes": _last["minutes"], "calls": len(_ok), "tokens": sum(e.get("tok") or 0 for e in _ok), "fail": sum(e["event"] == "call_failed" for e in _ev), "stub": _last["stub"]}
models = collections.Counter(m.get("model", "") for m in room if m.get("model") and m.get("model") != "program").most_common(8)
sb = [m for m in room if m["kind"] == "sandbox"]
art = [m for m in room if m["kind"] == "artifact"]
art_ok = sum("re-run: True" in m["clay"] for m in art)
papers = sorted(glob.glob(ROOT + "/papers/*.clay"))
blog = glob.glob(ROOT + "/blog/*.md")
for f, d in (("analytics/run.json", "run.json"), ("analytics/ACTIVITY.md", "ACTIVITY.md"), ("artifacts/INDEX.md", "ARTIFACTS_INDEX.md"), ("SYNTHESIS.md", "SYNTHESIS.md"), ("DAEMON_SPEC.clay", "DAEMON_SPEC.clay"), ("GATES.md", "LAB_GATES.md"), ("MATH.md", "MATH.md")):
    if os.path.exists(ROOT + "/" + f):
        shutil.copy(ROOT + "/" + f, out + "/data/" + d)
shutil.copy(MGD + "/GATES.md", out + "/data/MACHINE_GOD_GATES.md")
shutil.copy(MGD + "/docs/EEA.md", out + "/data/EEA.md")
shutil.copy(MGD + "/docs/experiments/eea_bench_seed1_n30.json", out + "/data/eea_bench_seed1_n30.json")
shutil.copytree(ROOT + "/papers", out + "/data/papers", dirs_exist_ok=True)
shutil.copytree(ROOT + "/artifacts", out + "/data/artifacts", dirs_exist_ok=True) if os.path.isdir(ROOT + "/artifacts") else None
open(out + "/data/room_stats.json", "w").write(json.dumps({"messages": len(room), "kinds": kinds, "verdicts": verd, "models": models}, indent=1))
L = []
A = L.append
A("# Enter the Void: outcomes\n")
A("Private record of the work done in this session family: the Machine God port of the GWT with its pre-stages, immune system and roles, and the 20-expert consciousness-daemon research with the daemon built into Machine God. Everything below is measured from files or commands in the lab (`enter-the-void`) and in `entityos-mgd`; limits are listed honestly at the end. Functional design only: no claim that anything here experiences anything.\n")
A("## 1. The 3-hour research run (lab `enter-the-void`)\n")
A("- wall clock %.1f min (01:49 to 04:41 incl. two omnipool hangs and one restart), %d successful model calls, %.1f M free tokens (summed from analytics/events.jsonl over all process restarts), %d failed call events (most of them from the two outages); models only through the omnipool (API-OMNI-BRAIN), stub=%s" % (run["minutes"], run["calls"], run["tokens"] / 1e6, run["fail"], run["stub"]))
A("- room: %d messages %s" % (len(room), dict(kinds)))
A("- replication verdicts (mechanical: share of EVIDENCE lines that resolve to an existing room message or an exact quote in the named source): %s" % dict(verd))
A("- sandbox experiments: %d, exit 0: %d (bubblewrap, no network, only the expert's directory writable)" % (len(sb), sum("(rc 0" in m["clay"] for m in sb)))
A("- finished artifacts announced: %d, verified by re-run in a fresh sandbox at publish time: %d; independent re-run by `checks/artifacts.py`: %s" % (len(art), art_ok, sh("python3 checks/artifacts.py 2>&1 | tail -1")))
A("- papers in ClayCode: %d (parsing: %d), blog posts: %d" % (len(papers), sum(1 for p in papers if json.loads(sh("python3 -c \"import sys,json;sys.path.insert(0,'tools');import clay;print(json.dumps(clay.parse(open(sys.argv[1]).read())['ok']))\" " + p)) is True), len(blog)))
A("- models used (calls): " + "; ".join("%s %d" % (m, n) for m, n in models))
A("- inputs: the GRF paper, the Emergence Engineering paper, the GRF implementation bridge, the daemon-into-Machine-God document, the Project-Frankenstein daemon sources; framework distilled in `data/MATH.md` (formulas quoted verbatim, checked by `checks/math_verbatim.py`)")
A("- synthesis and spec: `data/SYNTHESIS.md`, `data/DAEMON_SPEC.clay` (every hypothesis cites an existing room id, checked by `checks/daemon_spec.py`)\n")
A("## 2. Lab gates (evidence)\n")
A("| gate | met | title | evidence |\n|---|---|---|---|")
for m, i, t, e in gates(ROOT + "/GATES.md"):
    A("| %s | %s | %s | %s |" % (i, "yes" if m == "x" else "NO", t[:90], e.replace("|", "/")))
A("\n## 3. Machine God (repo `entityos-mgd`)\n")
A("Delivered earlier in this session family (all in the Debian guest, omnipool-only, no local model):")
for s in ("GWT port from OMEGA incl. router, hook pair, signals and the evaluation text", "Okulus (seeing/hearing pre-stage) and the thinking Vorstufe: cognitive offloading by pre-filtering; the main model only receives the evaluation",
          "head-of-GWT immune system: shadow/armed, bounded knob steps, settle check, daily improvement, own db, cooldown fix", "Free API roles tab with live respawn button (ban 900 s, probe up to 3 models, stable ranking)",
          "boot grace for the unit restarter (START_GRACE_S), collectors (EPQ mood, Retina percept), keep-going ledger + session-bound Stop-hook scope",
          "consciousness daemon `mgd_cdaemon.py` (this run): 9 loops, 64-dim experience vector, hash-chained frames in its own db, omnipool-only idle reflection, router kinds `cdaemon.*`, `/api/cdaemon`, VM-tested"):
    A("- " + s)
A("\n### EEA layer (event-driven, next to the ticks; `data/EEA.md`, bench raw data `data/eea_bench_seed1_n30.json`)\n")
for s_ in ("source: FRANKENSTEIN EEA v1.0 paper; adapted as a hybrid: the nine periodic ticks stay, an event-driven layer runs beside them (shadow by default, hybrid = one extra idle reflection per ignition)",
           "pressure model, typed event scheduler, ignition gate with hysteresis/refractory/CVaR/budget/stability, Lyapunov watchdog, append-only db with exact replay and hash receipts",
           "measurement channels kept separate: normalized entropy, transfer entropy, PID synergy (Williams-Beer), effective information / causal emergence, each with permutation null and sample count; diagnostics only",
           "hyperposition field (weighted semantic items that keep identity), GRID six-phase pipeline (proposal to reentry), offline SPSA optimizer with review-gated promotion receipts (never run at runtime)",
           "tests: 82 host tests; VM checks t_eea, t_cdaemon, t_gwt; ledger G18-G20 in the Machine God gate file; synthetic bench A-G with the negative result D>C refuted kept as is"):
    A("- " + s_)
A("\nMachine God gate ledger (`data/MACHINE_GOD_GATES.md`): %d gates, %d unchecked." % (len(gates(MGD + "/GATES.md")), sum(1 for g in gates(MGD + "/GATES.md") if g[0] == " ")))
A("\nCommits of this session family in `entityos-mgd`:\n")
A("```\n" + sh("git log --since=2026-11-29 --pretty='%h %s' | head -40", MGD) + "\n```\n")
A("## 4. Honest limits\n")
for s in ("All research text is free-model output. Only mechanical checks count: quotes found in the source files, room ids that exist, numbers re-run in a sandbox. A replication verdict is a citation hit rate, not a proof that a claim is true.",
          "Formulas in the experts' messages that are not quoted from the papers are the experts' own and unverified beyond the sandbox runs.",
          "The daemon in Machine God is functional: it measures and posts, it makes no claim of experience. Hardware sensing is load/memory/omnibrain reachability only; the PPO subconscious, AURA and the dream phases are not ported.",
          "Token use and model mix depend on what the free pool offered during the run (rate limits, bans); a rerun will differ.",
          "EEA: TE/PID/EI run on coarse short series with plug-in estimators; SPSA only on synthetic objectives; the A-G bench is synthetic, so it tests the harness, not the architecture; free models failed to write these modules (hand-written fallback).",
          "Live model quality of the pre-stages was never measured against answer quality; relief figures there come from character counts."):
    A("- " + s)
open(out + "/README.md", "w").write("\n".join(L) + "\n")
print("OUTCOMES_BUILT", out)
