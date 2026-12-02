#!/usr/bin/env python3
"""G3: harness unit tests (tests/test_*.py) must pass and cover omni client, ClayCode parser, sandbox, room, budget."""
import glob, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
need = {"omni", "clay", "sandbox", "room", "budget"}
have = {os.path.basename(f)[5:-3] for f in glob.glob(os.path.join(ROOT, "tests", "test_*.py"))}
if not need <= have:
    print("FAIL missing tests", sorted(need - have)); sys.exit(1)
r = subprocess.run([sys.executable, "-m", "pytest", "-q", os.path.join(ROOT, "tests")], capture_output=True, text=True, cwd=ROOT, timeout=600)
if r.returncode != 0:
    print("FAIL", r.stdout[-800:]); sys.exit(1)
print("HARNESS_TESTS_OK", r.stdout.strip().splitlines()[-1])
