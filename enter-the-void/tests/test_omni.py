import importlib, json, os, threading, http.server, pytest

MODELS = {"nvidia/good": 0.9, "nvidia/best": 0.99, "stub/t": 0.999}


def serve(fail=()):
    log = {"msgs": [], "key": None}

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def do_POST(self):
            n = int(self.headers.get("content-length", 0)); body = json.loads(self.rfile.read(n) or b"{}")
            if self.path == "/api/waehle":
                rang = [{"provider": "t" if m.startswith("stub") else "nvidia", "model": m, "p": p, "lat": 1.0, "status": "ok"} for m, p in MODELS.items()]
                out = {"klasse": body.get("klasse"), "rang": rang}
            else:
                log["key"] = self.headers.get("x-api-key"); log["msgs"].append(body["model"])
                if body["model"] in fail:
                    self.send_response(500); self.end_headers(); self.wfile.write(b"{}"); return
                out = {"content": [{"type": "text", "text": "hello from " + body["model"]}], "usage": {"input_tokens": 5, "output_tokens": 7}}
            raw = json.dumps(out).encode(); self.send_response(200); self.send_header("content-type", "application/json"); self.end_headers(); self.wfile.write(raw)
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, log


def load(monkeypatch, tmp_path, port=None, stub=False, cap=None):
    kf = tmp_path / "k"; kf.write_text("test-key-123\n")
    monkeypatch.setenv("LAB_OMNI_KEY_FILE", str(kf))
    monkeypatch.setenv("LAB_OUT", str(tmp_path))
    if port: monkeypatch.setenv("LAB_OMNI_BASE", "http://127.0.0.1:%d" % port)
    monkeypatch.setenv("LAB_STUB", "1" if stub else "")
    if cap: monkeypatch.setenv("LAB_TOKEN_CAP", str(cap))
    else: monkeypatch.delenv("LAB_TOKEN_CAP", raising=False)
    import omni
    return importlib.reload(omni)


def test_ask_uses_best_nonstub_model_and_sends_key(monkeypatch, tmp_path):
    s, log = serve(); o = load(monkeypatch, tmp_path, s.server_port)
    r = o.ask("sys", "user", "01 Cybernetics", "t", nur="nvidia/best")
    assert r and r["m"] == "nvidia/best" and "hello" in r["text"] and r["tok"] >= 12
    assert log["key"] == "test-key-123" and "stub/t" not in log["msgs"]


def test_failing_model_is_banned_and_next_one_used(monkeypatch, tmp_path):
    s, log = serve(fail=("nvidia/best",)); o = load(monkeypatch, tmp_path, s.server_port)
    r = o.ask("sys", "user", "02 Robotics", "t", nur="nvidia/best")
    assert r and r["m"] == "nvidia/good"
    o.ask("sys", "user", "02 Robotics", "t", nur="nvidia/best")
    assert log["msgs"].count("nvidia/best") == 1


def test_stub_mode_needs_no_network(monkeypatch, tmp_path):
    o = load(monkeypatch, tmp_path, port=1, stub=True)
    r = o.ask("sys", "user", "03 Sensor", "t")
    assert r and r["text"] and r["m"]


def test_budget_cap_raises(monkeypatch, tmp_path):
    s, _ = serve(); o = load(monkeypatch, tmp_path, s.server_port, cap=3)
    with pytest.raises(o.Budget):
        o.ask("sys" * 50, "user" * 50, "04", "t")


def test_experts_get_spread_over_home_models(monkeypatch, tmp_path):
    s, log = serve(); o = load(monkeypatch, tmp_path, s.server_port)
    for i in range(12):
        o.ask("s", "u", "expert-%d" % i, "t")
    assert len(set(log["msgs"])) == 2 and "stub/t" not in log["msgs"]
