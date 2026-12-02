#!/bin/bash
# API-OMNI-BRAIN bug watch: runs only when the source changed (or FORCE=1). Tests -> free finder agent -> DIFFERENT free agent must prove each finding with code quotes.
# Works on a snapshot, so a misbehaving agent can never touch the live source. Reports in ~/.local/share/omnipool/bugwatch/. Off switch: touch bugwatch/OFF
set -u
SRC="${OMNI_SRC:-$HOME/api-omni-brain-pull/repo/src}"
OUT="$HOME/.local/share/omnipool/bugwatch"
mkdir -p "$OUT"; [ -e "$OUT/OFF" ] && exit 0
exec 9>"$OUT/lock"; flock -n 9 || exit 0
TS=$(date +%Y%m%d-%H%M%S)
H=$(cat "$SRC"/omnipool/*.py "$SRC"/omnipool/ui*.js "$SRC"/tests/*.py 2>/dev/null | sha256sum | cut -c1-16)
[ "$H" = "$(cat "$OUT/last.hash" 2>/dev/null)" ] && [ -z "${FORCE:-}" ] && exit 0
SNAP="$OUT/snap"; rm -rf "$SNAP"; mkdir -p "$SNAP"; cp -r "$SRC/omnipool" "$SRC/tests" "$SNAP/"; find "$SNAP" -name __pycache__ -prune -exec rm -rf {} +
R="$OUT/$TS"; mkdir -p "$R"
# 1) tests (the radar timing test is load dependent and known to flap: reported, not blocking)
( cd "$SNAP" && timeout 900 nice -n 15 python3 -m pytest -q tests > "$R/tests.txt" 2>&1; echo "exit=$?" >> "$R/tests.txt" )
# 2) finder
timeout 1500 frank-agent -C "$SNAP" "BUG HUNT, read-only (do not create or edit any file). Python stdlib-only local API gateway in omnipool/ (focus on grok.py, server.py, anbieter.py, core.py, gehirn.py, integrieren.py). Find REAL defects: secret leaks (logs, errors, API responses, file modes), SSRF/redirect, auth/Host bypass, unbounded reads, races on sqlite or key rotation, wrong error handling, command execution paths. For each: file:line, a 1-line reproducer, the minimal fix. Only claims you verified by reading the code." > "$R/finder.md" 2>&1
# 3) verifier: a second free agent must quote the code that proves each finding; unproven ones are dropped
if grep -q "failed:" "$R/finder.md" && [ "$(wc -c < "$R/finder.md")" -lt 900 ]; then echo "pool resting: finder produced no report; retry next run" > "$R/verdict.md"
else
  timeout 1500 frank-agent -C "$SNAP" "VERIFY, read-only. Below is a list of claimed bugs from another model, which often invents or exaggerates. For EACH claim open the cited file and line, quote the exact code lines (verbatim) and decide: CONFIRMED (real defect with a concrete trigger), NOT-A-BUG (explain in one line) or UNCLEAR. Output a table, then a final list of CONFIRMED items with the minimal fix. Never confirm without a verbatim quote.
CLAIMS:
$(head -c 12000 "$R/finder.md")" > "$R/verdict.md" 2>&1
fi
if grep -q "^pool resting" "$R/verdict.md"; then :; else echo "$H" > "$OUT/last.hash"; fi     # a resting pool must not mark this source version as checked
CONF=$(grep -c "CONFIRMED" "$R/verdict.md" 2>/dev/null); CONF=${CONF:-0}
echo "$TS tests:$(tail -1 "$R/tests.txt") confirmed_mentions:$CONF report:$R" >> "$OUT/history.log"
