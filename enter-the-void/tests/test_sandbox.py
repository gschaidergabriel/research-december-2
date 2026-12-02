import os, sandbox


def r(tmp_path, code, **kw):
    return sandbox.run("07 Attention", code, out_root=str(tmp_path), **kw)


def test_stdout_captured_and_dir_per_expert(tmp_path):
    x = r(tmp_path, "print('hello')")
    assert x["ok"] and "hello" in x["stdout"] and os.path.dirname(x["path"]) == os.path.join(str(tmp_path), "sandbox", "07-Attention")


def test_timeout_kills(tmp_path):
    x = r(tmp_path, "while True: pass", timeout=2)
    assert not x["ok"] and x["rc"] != 0


def test_write_outside_fails_inside_works(tmp_path):
    outside = tmp_path / "outside.txt"
    x = r(tmp_path, "open('%s','w').write('x')\nprint('WROTE')" % outside)
    assert not outside.exists()
    assert "OK2" in r(tmp_path, "open('mine.txt','w').write('x')\nprint('OK2')")["stdout"]


def test_no_network(tmp_path):
    x = r(tmp_path, "import socket\ns=socket.socket()\ns.settimeout(2)\ntry:\n    s.connect(('127.0.0.1',8799)); print('CONNECTED')\nexcept Exception as e: print('BLOCKED')")
    assert "CONNECTED" not in x["stdout"]


def test_env_has_no_keys(tmp_path, monkeypatch):
    monkeypatch.setenv("NVIDIA_API_KEY", "secret-123")
    x = r(tmp_path, "import os\nprint(sorted(os.environ))")
    assert "secret-123" not in x["stdout"] and "NVIDIA" not in x["stdout"]


def test_cannot_read_home_secrets(tmp_path):
    x = r(tmp_path, "import os\nprint(os.path.exists(os.path.expanduser('~immortal369/mgd/secret/omni.key')))")
    assert "True" not in x["stdout"]


def test_two_experts_are_separate(tmp_path):
    a = sandbox.run("a", "open('f','w').write('1')", out_root=str(tmp_path)); b = sandbox.run("b", "import os\nprint(os.listdir('.'))", out_root=str(tmp_path))
    assert "'f'" not in b["stdout"]
