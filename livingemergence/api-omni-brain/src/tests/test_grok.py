"""grok.py against a fake grok2api (stdlib http.server): config/secret handling, provisioning, device poll mapping, SSO import, install guard. No network, no accounts."""
import json
import os
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from omnipool import anbieter as AN
from omnipool import grok


class Fake(BaseHTTPRequestHandler):
    log = []
    poll = (202, {"data": {"status": "pending"}})
    models = []

    def log_message(self, *a):
        pass

    def _send(self, code, obj, ctype="application/json"):
        data = obj if isinstance(obj, bytes) else json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        Fake.log.append(("GET", self.path, self.headers.get("Authorization", "")))
        if self.path == "/healthz":
            return self._send(200, {"ok": True})
        if self.path == "/v1/models":
            return self._send(200, {"data": [{"id": m} for m in Fake.models]})
        if self.path == "/api/admin/v1/accounts/summary":
            return self._send(200, {"data": {"available": 1, "attention": 0, "providers": {"grok_web": {"available": 1, "total": 2}}}})
        self._send(404, {})

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n)
        Fake.log.append(("POST", self.path, self.headers.get("Content-Type", ""), raw))
        if self.path == "/api/admin/v1/auth/login":
            return self._send(200, {"data": {"tokens": {"accessToken": "ADMINTOKEN"}}})
        if self.headers.get("Authorization") != "Bearer ADMINTOKEN":
            return self._send(401, {})
        if self.path == "/api/admin/v1/client-keys":
            return self._send(201, {"data": {"key": {"id": "1"}, "secret": "sk-fakeclientsecret"}})
        if self.path.endswith("/poll"):
            return self._send(*Fake.poll)
        if self.path == "/api/admin/v1/accounts/web/import":
            return self._send(200, b'event: progress\ndata: {"done":1}\n\nevent: complete\ndata: {"created":2,"updated":0,"skipped":1,"failed":0,"synced":2}\n\n', "text/event-stream")
        self._send(404, {})


@pytest.fixture()
def fake(tmp_path, monkeypatch):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    d = str(tmp_path)
    for name, val in {"DATA": d, "DIR": d + "/grok2api", "BIN": d + "/bin/grok2api", "PID": d + "/grok2api/p.pid", "LOG": d + "/grok2api/l.log", "CONF": d + "/grok2api/config.yaml",
                      "PWF": d + "/grok2api/admin.pw", "AUTO": d + "/grok2api/autostart", "PORT": port, "BASE": "http://127.0.0.1:%d" % port, "ADMIN": "http://127.0.0.1:%d/api/admin/v1" % port}.items():
        monkeypatch.setattr(grok, name, val)
    monkeypatch.setattr(AN, "DIR", d + "/provider.d")
    monkeypatch.setattr(AN, "KEYS", d + "/keys-custom.env")
    grok._TOK.update(t="", exp=0.0)
    Fake.log, Fake.models, Fake.poll = [], [], (202, {"data": {"status": "pending"}})
    grok.ensure_config()
    yield srv
    srv.shutdown()


def test_config_secrets_are_private_and_stable(fake):
    for f in (grok.CONF, grok.PWF):
        assert os.stat(f).st_mode & 0o777 == 0o600
    before = open(grok.CONF).read()
    assert grok.ensure_config() is False and open(grok.CONF).read() == before        # a new key would orphan stored credentials
    assert re.search(r'listen: "127\.0\.0\.1:\d+"', before)
    assert "replace-with" not in before


def test_provision_creates_one_key_and_profile(fake):
    Fake.models = ["grok-4", "grok-imagine"]
    r = grok.provision()
    assert r["key"] == "neu"
    assert [v for _s, v in AN.tokens("grok2api")] == ["sk-fakeclientsecret"]
    assert os.stat(grok.AN.KEYS).st_mode & 0o777 == 0o600
    again = grok.provision()
    assert again["key"] == "vorhanden" and again["modelle"] == 2                       # idempotent, no second key
    assert len(AN.tokens("grok2api")) == 1
    p = AN.liste()["grok2api"]
    assert p["chat_path"] == "/chat/completions" and p["base"].endswith("/v1") and p["modelle"] == ["grok-4", "grok-imagine"]


def test_status_never_contains_secrets(fake, monkeypatch):
    monkeypatch.setattr(grok, "laeuft", lambda: True)
    grok.provision()
    txt = json.dumps(grok.status())
    assert "sk-fakeclientsecret" not in txt and "ADMINTOKEN" not in txt and open(grok.PWF).read().strip() not in txt
    assert json.loads(txt)["konten"]["anbieter"]["grok_web"]["gesamt"] == 2


def test_device_poll_maps_statuses(fake):
    assert grok.geraet_poll("abcdef123456")["status"] == "pending"
    Fake.poll = (429, {})
    assert grok.geraet_poll("abcdef123456")["status"] == "pending"
    Fake.poll = (410, {})
    assert grok.geraet_poll("abcdef123456")["status"] == "expired"
    Fake.poll = (502, {})
    assert grok.geraet_poll("abcdef123456")["status"] == "error"
    Fake.poll = (200, {"data": {"status": "succeeded", "account": {"id": "9"}}})
    assert grok.geraet_poll("abcdef123456")["status"] == "succeeded"
    with pytest.raises(grok.GrokError):
        grok.geraet_poll("../../etc")                                                  # session id goes into the URL path


def test_sso_import_is_multipart_and_reads_counters(fake):
    r = grok.sso_import("tokenA\ntokenB\n", "web")
    assert (r["created"], r["skipped"], r["synced"]) == (2, 1, 2)
    post = [e for e in Fake.log if e[0] == "POST" and e[1].endswith("/web/import")][0]
    assert post[2].startswith("multipart/form-data; boundary=") and b'name="file"' in post[3] and b"tokenA" in post[3]
    assert "tokenA" not in json.dumps(r)
    with pytest.raises(grok.GrokError):
        grok.sso_import("   ", "web")
    with pytest.raises(grok.GrokError):
        grok.sso_import("x", "../admin")


def test_install_accepts_only_own_elf(tmp_path, fake):
    bad = tmp_path / "script.sh"
    bad.write_text("#!/bin/sh\necho hi\n")
    with pytest.raises(grok.GrokError):
        grok.install(str(bad))
    good = tmp_path / "bin-src"
    good.write_bytes(b"\x7fELF" + b"\0" * 64)
    r = grok.install(str(good))
    assert os.access(grok.BIN, os.X_OK) and len(r["sha256"]) == 16
    wide = tmp_path / "wide"
    wide.write_bytes(b"\x7fELF")
    os.chmod(wide, 0o666)
    with pytest.raises(grok.GrokError):
        grok.install(str(wide))


def test_admin_relogin_on_401(fake):
    grok._TOK.update(t="stale", exp=9e18)
    st, _ = grok._admin("POST", "/client-keys", {"name": "x"})
    assert st == 201


def test_media_manifest_only_with_models(fake):
    from omnipool import integrieren
    assert integrieren.media("http://127.0.0.1:8799") is None
    AN.speichere(grok.profile(["grok-imagine"]))
    m = integrieren.media("http://127.0.0.1:8799")
    assert m["image_generate"]["url"].endswith("/x/grok2api/images/generations")
    assert "grok2api" in integrieren.manifest("http://127.0.0.1:8799", "1")["media"]["provider"]
