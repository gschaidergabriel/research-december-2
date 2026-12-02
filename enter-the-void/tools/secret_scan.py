#!/usr/bin/env python3
"""Secret-Scan vor jedem Commit/Push: meldet nur Datei+Muster, nie den Wert. Exit 1 bei Treffer."""
import os, re, subprocess, sys
PAT = {
    "nvidia": r"nvapi" r"-[A-Za-z0-9_-]{20,}", "groq": r"gsk" r"_[A-Za-z0-9]{20,}", "sk": r"\bsk-[A-Za-z0-9_-]{20,}",
    "aws": r"AKIA[0-9A-Z]{16}", "github": r"\b(ghp|gho|ghs|ghu)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}",
    "slack": r"xox[bp]-[A-Za-z0-9-]{10,}", "pem": r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "google": r"AIza[0-9A-Za-z_-]{30,}",
    "bearer": r"Bearer\s+[A-Za-z0-9._~+/-]{30,}",
    "zuweisung": r"(?i)(api[_-]?key|token|secret|passw(or)?d)\s*[:=]\s*[\"']?[A-Za-z0-9/+_\-]{24,}",
}
RX = {k: re.compile(v) for k, v in PAT.items()}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def scan_text(text):
    return sorted({k for k, rx in RX.items() if rx.search(text)})


def files():
    out = subprocess.run(["git", "-C", ROOT, "ls-files", "-co", "--exclude-standard"], capture_output=True, text=True).stdout
    return [f for f in out.split("\n") if f and f != "tools/secret_scan.py"]


def main():
    bad = 0
    for f in files():
        p = os.path.join(ROOT, f)
        try:
            t = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        hit = scan_text(t)
        if hit:
            bad += 1
            print("TREFFER %s: %s" % (f, ",".join(hit)))
    print("secret_scan: %d Datei(en) mit Treffer" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
