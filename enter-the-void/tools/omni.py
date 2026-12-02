"""Model access for the lab: ONLY through the omnipool (API-OMNI-BRAIN, default http://127.0.0.1:8799). No provider URL, no key in this repo.
Rank = POST /api/waehle (order is exploratory, so: status ok, provider != 't', sort by -p, latency, name). Call = POST /v1/messages (anthropic format).
Key is read from LAB_OMNI_KEY_FILE (default ~/mgd/secret/omni.key) and never printed. LAB_STUB=1 -> offline deterministic stub (dry runs, tests)."""
import hashlib, json, os, threading, time, urllib.request

LIMIT = 14000                       # hard cap per call (reasoning models think inside the same budget)
BAN_S = 900
_L = threading.Lock()
USED = {"tok": 0, "calls": 0, "fail": 0}
SEM = threading.Semaphore(int(os.environ.get("LAB_WORKERS", "6")))
_ban, _rank_cache = {}, {}


class Budget(Exception):
    pass


def _base():
    return os.environ.get("LAB_OMNI_BASE", "http://127.0.0.1:8799")


def _key():
    return open(os.environ.get("LAB_OMNI_KEY_FILE", os.path.expanduser("~/mgd/secret/omni.key"))).read().strip()


def _post(path, body, headers, timeout):
    rq = urllib.request.Request(_base() + path, json.dumps(body).encode(), dict({"content-type": "application/json"}, **headers))
    return json.load(urllib.request.urlopen(rq, timeout=timeout))


def ranked(klasse):
    """healthy models of a class, best first; cached 60 s; banned ones left out"""
    now = time.time()
    c = _rank_cache.get(klasse)
    if not c or now - c[0] > 60:
        rang = _post("/api/waehle", {"klasse": klasse}, {"X-Omnipool": "1"}, 20).get("rang", [])
        good = [r for r in rang if r.get("status") == "ok" and r.get("provider") != "t" and r.get("model")]
        good.sort(key=lambda r: (-(r.get("p") or 0.0), r["lat"] if r.get("lat") is not None else 99.0, r["model"]))
        c = _rank_cache[klasse] = (now, [r["model"] for r in good])
    with _L:
        for m in [m for m, t in _ban.items() if t <= now]:
            del _ban[m]
        return [m for m in c[1] if m not in _ban]


def _order(models, who, nur):
    """each expert starts at its own home model (stable hash over the top 8) so 20 experts do not hit one model"""
    if nur:
        pref = [m for m in models if m in (nur if isinstance(nur, (list, tuple, set)) else [nur])]
        return pref + [m for m in models if m not in pref]
    top = models[:8]
    if not top:
        return models
    i = int(hashlib.sha256(str(who).encode()).hexdigest(), 16) % len(top)
    return top[i:] + top[:i] + models[8:]


def _call(model, system, user, max_tokens):
    d = _post("/v1/messages", {"model": model, "max_tokens": min(max_tokens, LIMIT), "system": system, "messages": [{"role": "user", "content": user}]},
              {"anthropic-version": "2023-06-01", "x-api-key": _key()}, 300)
    text = "".join(b.get("text", "") for b in d.get("content", []) if b.get("type") == "text")
    u = d.get("usage") or {}
    return text, int((u.get("input_tokens") or 0) + (u.get("output_tokens") or 0))


def ask(system, user, who, phase, klasse="reason", nur=None, max_tokens=4000, valid=None, fallback=None):
    """-> dict(text, p, m, ms, tok) or None. Raises Budget when the run-wide cap would be exceeded."""
    cap = int(os.environ.get("LAB_TOKEN_CAP", "6000000"))
    est_in = (len(system) + len(user)) // 3
    with _L:
        if USED["tok"] + est_in > cap:
            raise Budget("token cap %d reached" % cap)
    if os.environ.get("LAB_STUB"):
        t0 = time.time(); text = stub_reply(system, user, who, phase)
        tok = est_in + len(text) // 3
        with _L:
            USED["tok"] += tok; USED["calls"] += 1
        return {"text": text, "p": "stub", "m": "stub/offline", "ms": int((time.time() - t0) * 1000), "tok": tok}
    models = None
    for wait in (0, 20, 60, 120):                    # an unresponsive pool is waited out (measured: it hung twice in the 3 h run), not counted as an instant failure
        time.sleep(wait)
        try:
            models = _order(ranked(klasse), who, nur)
            break
        except Exception:
            continue
    if models is None:
        with _L:
            USED["fail"] += 1
        return None
    for model in models[:4]:
        with SEM:
            t0 = time.time()
            try:
                text, tok = _call(model, system, user, max_tokens)
                if not text.strip() or (valid and not valid(text)):
                    raise ValueError("empty or invalid")
                tok = tok or est_in + len(text) // 3
                with _L:
                    USED["tok"] += tok; USED["calls"] += 1
                return {"text": text, "p": model.split("/")[0], "m": model, "ms": int((time.time() - t0) * 1000), "tok": tok}
            except Exception:
                with _L:
                    USED["fail"] += 1
                    _ban[model] = time.time() + BAN_S
    return None


def stub_reply(system, user, who, phase):
    """deterministic offline reply shaped by phase (message | verdict | paper | blog | text)"""
    h = hashlib.sha256((str(who) + phase + user[-200:]).encode()).hexdigest()[:8]
    if phase == "paper":
        return ("// title: Stub paper %s\n// author: %s\n// ## Abstract\n// A functional design target, stub text.\nmodule lab.paper.s%s\n"
                "hypothesis h_%s_a // the daemon workspace is a generative map F(R_t, E_t)\nhypothesis h_%s_b // residual R_NL separates affine from coupled updates\n"
                "hypothesis h_%s_c // attention entropy bounds broadcast width\ninvariant inv_%s // budget never exceeded\n"
                "architecture arch_%s {\nstateAuthority core\npath sense -> gate -> broadcast\n}\nfn step(R_t, E_t) {\nreturn F(R_t, E_t)\n}\n"
                "promotion h_%s_a -> sandbox -> replicated -> artifact\nEVIDENCE: room#1 stub evidence\nRESULT: stub\n") % ((h, who, h) + (h,) * 6)
    if phase == "verdict":
        return "// replication check\nVERDICT: ACCEPTED | stub citation hit rate 80%%\nEVIDENCE: room#1 stub %s\n" % h
    if phase == "blog":
        return "# Stub post %s\n\nA short stub blog post by %s about the framework.\n" % (h, who)
    if phase == "code":
        return "print('STUB_OK')\n"
    return "// stub message\nmodule lab.msg.m%s\nhypothesis h_%s // stub claim by %s\nEVIDENCE: room#1 stub\n" % (h, h, who)
