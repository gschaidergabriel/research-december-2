"""Per-expert sandbox: <out>/sandbox/<expert>/ ; experiments run in bubblewrap (read-only system, only the expert's dir writable, no network, own PID space),
with CPU/memory/file-size limits and a hard timeout; scrubbed environment (no keys). Fallback without bwrap: unshare -rn + limits (writes then NOT confined: reported)."""
import os, re, resource, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def out_root(out_root_=None):
    return out_root_ or os.environ.get("LAB_OUT") or ROOT


def slug(expert_id):
    return re.sub(r"[^A-Za-z0-9_.-]+", "-", str(expert_id)).strip("-") or "x"


def dir_for(expert_id, out_root_=None):
    d = os.path.join(out_root(out_root_), "sandbox", slug(expert_id))
    os.makedirs(d, exist_ok=True)
    return d


def _limits(mem_mb, cpu_s):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (mem_mb << 20, mem_mb << 20))
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_s, cpu_s))
        resource.setrlimit(resource.RLIMIT_FSIZE, (64 << 20, 64 << 20))
        os.setsid()
    return f


def run_dir(d, entry, timeout=20, mem_mb=512):
    """run `python3 -I entry` with cwd = d (d is the only writable place)"""
    env = {"PATH": "/usr/bin:/bin", "HOME": d, "PYTHONHASHSEED": "0", "LANG": "C.UTF-8"}
    py = shutil.which("python3") or sys.executable
    if shutil.which("bwrap"):
        cmd = ["bwrap", "--ro-bind", "/usr", "/usr", "--ro-bind", "/lib", "/lib", "--ro-bind", "/lib64", "/lib64", "--ro-bind", "/bin", "/bin", "--ro-bind", "/etc/alternatives", "/etc/alternatives",
               "--tmpfs", "/tmp", "--dev", "/dev", "--proc", "/proc", "--bind", d, d, "--unshare-all", "--die-with-parent", "--chdir", d, "/usr/bin/python3", "-I", entry]
        confined = True
    else:
        cmd, confined = ["unshare", "-rn", py, "-I", entry], False
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=d, env=env, capture_output=True, text=True, timeout=timeout, preexec_fn=_limits(mem_mb, max(2, int(timeout))))
        rc, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, so, se = -1, (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""), "timeout after %ss" % timeout
    return {"ok": rc == 0, "rc": rc, "stdout": so[-4000:], "stderr": se[-2000:], "path": os.path.join(d, entry), "ms": int((time.time() - t0) * 1000), "confined": confined}


def run(expert_id, code, timeout=20, mem_mb=512, out_root=None):
    d = dir_for(expert_id, out_root)
    n = len([x for x in os.listdir(d) if x.startswith("exp_")]) + 1
    fn = "exp_%03d.py" % n
    open(os.path.join(d, fn), "w").write(code)
    return run_dir(d, fn, timeout, mem_mb)
