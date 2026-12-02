#!/usr/bin/env python3
"""Generate -> test -> repair loop with free models (omnipool only). The tests are the acceptance and are never edited here.
usage: gen_loop.py TARGET.py TEST.py [--ctx FILE]... [--brief "text"] [--rounds N]
Writes TARGET only when it changed; exit 0 only when pytest passes on TEST."""
import argparse, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import clay, omni

ap = argparse.ArgumentParser()
ap.add_argument("target"); ap.add_argument("test"); ap.add_argument("--ctx", action="append", default=[]); ap.add_argument("--brief", default=""); ap.add_argument("--rounds", type=int, default=6)
a = ap.parse_args()
tname = os.path.basename(a.target)
SYS = "You are a senior Python engineer. Output ONLY the complete source of the requested file: no markdown fences, no commentary. Python 3 standard library only. Small, readable, no unrequested features."
tests = open(a.test).read()
ctx = "\n\n".join("=== %s ===\n%s" % (os.path.basename(f), open(f).read()) for f in a.ctx)
import re
STRONG = ["nvidia/nemotron-3-ultra-550b-a55b", "stepfun-ai/step-5-preview", "minimaxai/minimax-m3.1-flash", "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning"]
last, fail, best, best_fail = "", "", None, 10 ** 6
for rnd in range(a.rounds):
    prompt = "Write the file %s so that ALL of these tests pass.\n\n=== TESTS (%s) ===\n%s\n\n%s\n%s" % (tname, os.path.basename(a.test), tests, ("=== CONTEXT ===\n" + ctx) if ctx else "", a.brief)
    if fail:
        prompt += "\n\n=== YOUR PREVIOUS VERSION ===\n%s\n\n=== PYTEST OUTPUT (fix exactly these failures, keep everything that passed) ===\n%s" % (last, fail[-3500:])
    r = omni.ask(SYS, prompt, "gen:" + tname, "code", klasse="code", max_tokens=9000, nur=STRONG[rnd % len(STRONG)])
    if not r:
        print("round %d: no model answer" % rnd); continue
    src = clay.strip_fences(r["text"]).strip() + "\n"
    open(a.target, "w").write(src); last = src
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", a.test], cwd=os.path.dirname(os.path.abspath(a.test)), capture_output=True, text=True, timeout=300)
    fail = p.stdout + p.stderr
    nf = int((re.search(r"(\d+) failed", fail) or [0, 0 if p.returncode == 0 else 99])[1]) + int((re.search(r"(\d+) error", fail) or [0, 0])[1])
    if nf < best_fail:
        best, best_fail = src, nf
    else:
        last = best; open(a.target, "w").write(best)       # a worse version is dropped, the best one so far is what gets repaired next
    print("round %d model=%s rc=%d %s" % (rnd, r["m"], p.returncode, fail.strip().splitlines()[-1][:100] if fail.strip() else ""))
    if p.returncode == 0:
        sys.exit(0)
sys.exit(1)
