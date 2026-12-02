#!/usr/bin/env python3
"""G6: every formula quoted in MATH.md (lines `FORMULA: ...` with `SOURCE: grf|emergence`) appears verbatim (whitespace/dash-normalised) in the paper text."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
norm = lambda s: re.sub(r"[\s‐-―−]+", "", s)
src = {k: norm(open(os.path.join(ROOT, "inputs", k + ".txt"), errors="ignore").read()) for k in ("grf", "emergence")}
md = open(os.path.join(ROOT, "MATH.md")).read() if os.path.exists(os.path.join(ROOT, "MATH.md")) else ""
rows = re.findall(r"^FORMULA:\s*(.+)\nSOURCE:\s*(grf|emergence)", md, re.M)
miss = [f for f, s in rows if norm(f) not in src[s]]
if len(rows) < 12 or miss:
    print("FAIL formulas", len(rows), "missing", miss[:5]); sys.exit(1)
print("MATH_VERBATIM_OK", len(rows))
