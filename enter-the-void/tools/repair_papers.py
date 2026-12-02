#!/usr/bin/env python3
"""Re-repair papers/*.clay that do not parse (up to 4 rounds each, through the omnipool). Original kept as NAME.clay.orig."""
import glob, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import clay, omni, prompts
ROOT = os.path.dirname(HERE)
for p in sorted(glob.glob(ROOT + "/papers/*.clay")):
    t = open(p).read(); r = clay.parse(t)
    if r["ok"]:
        continue
    if not os.path.exists(p + ".orig"):
        shutil.copy(p, p + ".orig")
    for rnd in range(4):
        errs = "; ".join(r.get("errors", [])[:8])
        a = omni.ask("You repair ClayCode. Output ONLY the corrected document, no fences, no prose.",
                     prompts.PRIMER + "\n\nThis document does not parse. Parser errors: " + errs + "\nKeep the content and meaning; turn every non-ClayCode line (assert, return, note, bare braces, prose) into a `// comment` line or a valid construct (module, hypothesis, invariant, architecture{stateAuthority, path}, fn(...){...}, promotion, EVIDENCE:, RESULT:).\n\n" + t,
                     os.path.basename(p), "repair", klasse="code", max_tokens=9000)
        if not a:
            continue
        t2 = clay.strip_fences(a["text"]); r2 = clay.parse(t2)
        if r2["ok"] or len(r2.get("errors", [])) < len(r.get("errors", [])):
            t, r = t2, r2
        if r["ok"]:
            break
    open(p, "w").write(t)
    print(os.path.basename(p), "OK" if r["ok"] else "STILL_INVALID " + "; ".join(r.get("errors", [])[:2]))
