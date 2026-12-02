"""smallH bridge: 20-parallel gate, least-loaded keys, learned caps, end-to-end through server.beschaffe against a fake upstream."""
import json
import os
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("OMNIPOOL_HOME", tempfile.mkdtemp())
from omnipool import core, entitaet, gehirn, server, smallh_bridge as B  # noqa: E402


def fresh_gate(limit):
    B.GATE = B.Gate(limit)
    B.MAX_PARALLEL = limit
    B.QUEUE_WAIT = 30


def test_gate_caps_parallelism_at_limit_and_serves_everyone():
    fresh_gate(20)
    active, peak, lock = [0], [0], threading.Lock()

    def fn(c, cands, body, stream, app, klasse):
        with lock:
            active[0] += 1
            peak[0] = max(peak[0], active[0])
        time.sleep(0.15)
        with lock:
            active[0] -= 1
        return {"ok": 1}, "p", "m", 0

    out = []
    ts = [threading.Thread(target=lambda: out.append(B.run(fn, None, [], {}, False, "a", "k"))) for _ in range(60)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert len(out) == 60 and all(r[0] == {"ok": 1} for r in out)
    assert peak[0] == 20, peak
    s = B.GATE.snapshot()
    assert s["active"] == 0 and s["peak"] == 20 and s["total"] == 60 and s["rejected"] == 0


def test_gate_queue_timeout_returns_error_not_hang():
    fresh_gate(1)
    B.QUEUE_WAIT = 0.2
    ev = threading.Event()
    t = threading.Thread(target=lambda: B.run(lambda *a: (ev.wait(2), ({"x": 1}, "p", "m", 0))[1], None, [], {}, False, "a", "k"))
    t.start()
    time.sleep(0.05)
    r = B.run(lambda *a: ({"x": 2}, "p", "m", 0), None, [], {}, False, "a", "k")
    assert r[0] is None and "busy" in r[1][0]
    ev.set()
    t.join()
    assert B.GATE.snapshot()["active"] == 0 and B.GATE.snapshot()["rejected"] == 1


def test_nested_call_does_not_deadlock():
    fresh_gate(1)

    def inner(*a):
        return {"in": 1}, "p", "m", 0

    def outer(*a):
        return B.run(inner, None, [], {}, False, "a", "k")

    r = B.run(outer, None, [], {}, False, "a", "k")
    assert r[0] == {"in": 1}
    assert B.GATE.snapshot()["active"] == 0


def test_stream_holds_slot_until_exhausted_or_closed():
    fresh_gate(2)
    r = B.run(lambda *a: (iter([b"a", b"b"]), "p", "m", 0), None, [], {}, True, "a", "k")
    assert B.GATE.snapshot()["active"] == 1
    assert list(r[0]) == [b"a", b"b"]
    assert B.GATE.snapshot()["active"] == 0
    r2 = B.run(lambda *a: (iter([b"a"]), "p", "m", 0), None, [], {}, True, "a", "k")
    r2[0].close()
    r2[0].close()
    assert B.GATE.snapshot()["active"] == 0


def test_gate_released_when_call_raises():
    fresh_gate(1)
    try:
        B.run(lambda *a: 1 / 0, None, [], {}, False, "a", "k")
    except ZeroDivisionError:
        pass
    assert B.GATE.snapshot()["active"] == 0


# ---------------------------------------------------------------- end to end through server.beschaffe
class Up(BaseHTTPRequestHandler):
    lock = threading.Lock()
    active = 0
    peak = 0
    per_key = {}
    seen_max = []
    limit_tokens = 4096

    def log_message(self, *a):
        pass

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(n))
        key = (self.headers.get("Authorization") or "").replace("Bearer ", "")
        with Up.lock:
            Up.active += 1
            Up.peak = max(Up.peak, Up.active)
            Up.per_key[key] = Up.per_key.get(key, 0) + 1
            Up.seen_max.append(body.get("max_tokens"))
        try:
            time.sleep(0.3)
            if (body.get("max_tokens") or 0) > Up.limit_tokens:
                msg = json.dumps({"error": {"message": "max_tokens must be <= %d" % Up.limit_tokens}}).encode()
                self.send_response(400)
            else:
                msg = json.dumps({"model": body["model"], "choices": [{"message": {"content": "ok"}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 5, "completion_tokens": 2}}).encode()
                self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(msg)))
            self.end_headers()
            self.wfile.write(msg)
        finally:
            with Up.lock:
                Up.active -= 1

    def do_GET(self):
        self.send_response(404)
        self.end_headers()


def test_end_to_end_20_parallel_spread_keys_and_learned_cap(monkeypatch, tmp_path):
    fresh_gate(20)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Up)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = "http://127.0.0.1:%d/v1/chat/completions" % srv.server_address[1]
    toks = ["tok-%d" % i for i in range(10)]
    monkeypatch.setenv("MODELCAPS_DB", str(tmp_path / "caps.json"))
    monkeypatch.setattr(B, "_caps_obj", [None])
    monkeypatch.setattr(core, "chat_url", lambda p: url)
    monkeypatch.setattr(core, "tokens_of", lambda p: toks)
    monkeypatch.setattr(core, "auth_kopf", lambda p, t: {"Authorization": "Bearer " + t})
    monkeypatch.setattr(entitaet, "rahmen_fuer", lambda *a: None)
    monkeypatch.setattr(entitaet, "rahme_body", lambda body, rahmen: dict(body))
    monkeypatch.setattr(entitaet, "timeout_fuer", lambda *a: 20)
    monkeypatch.setattr(entitaet, "beobachte", lambda *a, **k: None)
    monkeypatch.setattr(gehirn, "lerne", lambda *a, **k: None)
    monkeypatch.setattr(gehirn, "gut", lambda *a: None)
    gehirn.KEYCOOL.clear()
    gehirn.KEYMODEL.clear()
    Up.peak, Up.per_key, Up.seen_max, Up.active = 0, {}, [], 0

    res, errs = [], []

    def one(i):
        r = server.beschaffe(None, [("fake", "m-1")], {"messages": [{"role": "user", "content": "hi %d" % i}], "max_tokens": 100000}, False, "t", "auto")
        (res if r[0] is not None else errs).append(r)

    ts = [threading.Thread(target=one, args=(i,)) for i in range(40)]
    t0 = time.time()
    [t.start() for t in ts]
    [t.join() for t in ts]
    took = time.time() - t0
    assert not errs, errs[:2]
    assert len(res) == 40
    assert Up.peak <= 20, "upstream saw %d concurrent" % Up.peak
    assert Up.peak >= 10, "gate too tight: %d" % Up.peak
    assert B.GATE.snapshot()["peak"] == 20
    assert took < 25, took
    # keys spread over all ten tokens, none starved or hogging
    assert len(Up.per_key) == 10, Up.per_key
    assert max(Up.per_key.values()) <= 20, Up.per_key  # random tie-break among idle keys: no key may take over half
    # the first call(s) asked for 100000 -> provider said <= 4096 -> learned and retried; later calls use 4096 directly
    assert any(x == 4096 for x in Up.seen_max)
    assert Up.seen_max.count(100000) <= 20
    ent = B._caps().entry("fake", "m-1")
    assert ent and ent["max_out"] == 4096
    srv.shutdown()


def test_caps_off_switch_keeps_body(monkeypatch):
    monkeypatch.setenv("MODELCAPS", "off")
    cur = {"messages": [], "max_tokens": 77}
    assert B.plan_body("p", "m", cur, "tok") == (cur, None)
    assert B.learn("p", "m", 400, "max_tokens must be <= 5", 1, 100) is None


def test_stats_shape():
    fresh_gate(20)
    s = B.stats()
    assert s["limit"] == 20 and set(s) >= {"active", "waiting", "peak", "total", "rejected", "keys_in_flight", "caps_on", "default_max_tokens"}
