#!/usr/bin/env python3
"""G4: secret scan over the whole tree (tools/secret_scan.py) plus the omnipool key value must not appear anywhere."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "secret_scan.py")], capture_output=True, text=True, cwd=ROOT)
if r.returncode != 0 or " 0 Datei" not in r.stdout:
    print("FAIL", r.stdout[-400:], r.stderr[-200:]); sys.exit(1)
k = os.path.expanduser("~/mgd/secret/omni.key")
if os.path.exists(k):
    key = open(k).read().strip()
    g = subprocess.run(["grep", "-rIlF", key, ROOT, "--exclude-dir=.git"], capture_output=True, text=True)
    if g.stdout.strip():
        print("FAIL omni key value found in", len(g.stdout.split())); sys.exit(1)
print("SECRETS_CLEAN")
