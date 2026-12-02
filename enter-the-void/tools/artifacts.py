"""Finished artifacts: an expert builds in its sandbox, then publish() copies the files to artifacts/<expert>/<name>/ with MANIFEST.json
{expert,name,kind,files[{path,sha256}],run,expect,claims,room_refs}. Only a mechanical re-run in a fresh sandbox (stdout contains `expect`) makes it `verified`."""
import hashlib, json, os, re, shutil, tempfile
import sandbox

KINDS = ("code", "dataset", "simulation", "diagram", "spec", "tests")


def publish(expert, name, files, kind, run, expect, claims=(), room_refs=(), out_root=None):
    """files: {relative path: text}; run: entry python file inside files. -> manifest dict + 'verified' bool + 'why'"""
    root = out_root or os.environ.get("LAB_OUT") or sandbox.ROOT
    name = re.sub(r"[^A-Za-z0-9_-]+", "-", name)[:40] or "artifact"
    d = os.path.join(root, "artifacts", sandbox.slug(expert), name)
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for p, txt in files.items():
        if p.startswith("/") or ".." in p.split("/"):
            return {"verified": False, "why": "bad path"}
        os.makedirs(os.path.dirname(os.path.join(d, p)) or d, exist_ok=True)
        open(os.path.join(d, p), "w").write(txt)
    m = {"expert": expert, "name": name, "kind": kind if kind in KINDS else "code", "run": "python3 " + run, "expect": expect, "claims": list(claims), "room_refs": list(room_refs),
         "files": [{"path": p, "sha256": hashlib.sha256(open(os.path.join(d, p), "rb").read()).hexdigest()} for p in sorted(files)]}
    if run not in files or not expect:
        m.update(verified=False, why="entry or expect missing")
    else:
        r = sandbox.run_dir(d, run, timeout=60)
        ok = r["ok"] and expect in r["stdout"]
        m.update(verified=ok, why="" if ok else ("rc %s: %s" % (r["rc"], (r["stderr"] or r["stdout"])[-200:])))
    # the manifest on disk carries no 'verified' claim a checker should trust; checks/artifacts.py re-runs everything
    json.dump({k: v for k, v in m.items() if k not in ("verified", "why")}, open(os.path.join(d, "MANIFEST.json"), "w"), indent=1)
    return m


def index(out_root=None):
    root = out_root or os.environ.get("LAB_OUT") or sandbox.ROOT
    rows = ["# Artifacts (verified = re-run by the program in a fresh sandbox)", ""]
    import glob
    for mf in sorted(glob.glob(os.path.join(root, "artifacts", "*", "*", "MANIFEST.json"))):
        m = json.load(open(mf)); rows.append("- `%s/%s` (%s): %s" % (m["expert"], m["name"], m["kind"], m["expect"][:60]))
    os.makedirs(os.path.join(root, "artifacts"), exist_ok=True)
    open(os.path.join(root, "artifacts", "INDEX.md"), "w").write("\n".join(rows) + "\n")
