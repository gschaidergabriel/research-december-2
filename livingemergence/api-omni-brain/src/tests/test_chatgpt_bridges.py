import os
import json
import tempfile
import pytest
from pathlib import Path

from omnipool.chatgpt_bridges import codex, box, status as bridges_status
from omnipool.chatgpt_bridges._error import BridgeError


@pytest.fixture
def tmp_state(monkeypatch, tmp_path):
    state_dir = tmp_path / "chatgpt"
    monkeypatch.setenv("OMNIPOOL_CHATGPT_DIR", str(state_dir))
    monkeypatch.setenv("OMNIPOOL_CHATGPT_CAP", "1")
    yield state_dir


@pytest.fixture
def fake_codex_success(tmp_path):
    script = tmp_path / "codex"
    script.write_text("""#!/bin/bash
cat <<'EOF'
{"type":"item.completed","item":{"type":"agent_message","text":"Hello from codex"}}
{"type":"turn.completed","usage":{"input_tokens":10,"output_tokens":5}}
EOF
""")
    script.chmod(0o755)
    return str(script)


@pytest.fixture
def fake_codex_fail(tmp_path):
    script = tmp_path / "codex"
    script.write_text("""#!/bin/bash
echo '{"type":"error","message":"codex failed"}' >&2
exit 1
""")
    script.chmod(0o755)
    return str(script)


@pytest.fixture
def fake_codex_env_capture(tmp_path):
    capture_file = tmp_path / "env_capture.txt"
    script = tmp_path / "codex"
    script.write_text(f"""#!/bin/bash
env | sort > {capture_file}
cat <<'EOF'
{{"type":"item.completed","item":{{"type":"agent_message","text":"ok"}}}}
{{"type":"turn.completed","usage":{{"input_tokens":1,"output_tokens":1}}}}
EOF
""")
    script.chmod(0o755)
    return str(script), capture_file


def test_default_off(tmp_state):
    assert not codex.enabled()
    with pytest.raises(BridgeError) as exc:
        codex.ask([{"role": "user", "content": "hi"}])
    assert exc.value.code == 3


def test_enable_then_ask(tmp_state, fake_codex_success, monkeypatch):
    monkeypatch.setenv("CODEX_BIN", fake_codex_success)
    st = codex.enable(True)
    assert st["enabled"] is True
    assert st["codex_found"] is True
    result = codex.ask([{"role": "user", "content": "hi"}])
    assert result["choices"][0]["message"]["content"] == "Hello from codex"
    assert result["model"] == "chatgpt/codex"


def test_privacy_refusal(tmp_state, fake_codex_success, monkeypatch):
    monkeypatch.setenv("CODEX_BIN", fake_codex_success)
    codex.enable(True)
    with pytest.raises(BridgeError) as exc:
        codex.ask([{"role": "user", "content": "my key is sk-abcdefghijklmnopqrst"}])
    assert exc.value.code == 5
    assert "privacy refusal" in exc.value.message


def test_cap_exhausted(tmp_state, fake_codex_success, monkeypatch):
    monkeypatch.setenv("CODEX_BIN", fake_codex_success)
    codex.enable(True)
    codex.ask([{"role": "user", "content": "first"}])
    with pytest.raises(BridgeError) as exc:
        codex.ask([{"role": "user", "content": "second"}])
    assert exc.value.code == 4


def test_codex_missing(tmp_state, monkeypatch):
    monkeypatch.setenv("CODEX_BIN", "/nonexistent/codex")
    monkeypatch.delenv("PATH", raising=False)
    codex.enable(True)
    with pytest.raises(BridgeError) as exc:
        codex.ask([{"role": "user", "content": "hi"}])
    assert exc.value.code == 2


def test_codex_failure_sets_last_error(tmp_state, fake_codex_fail, monkeypatch):
    monkeypatch.setenv("CODEX_BIN", fake_codex_fail)
    codex.enable(True)
    with pytest.raises(BridgeError) as exc:
        codex.ask([{"role": "user", "content": "hi"}])
    assert exc.value.code == 1
    st = codex.status()
    assert st["last_error"] == 1


def test_env_stripped(tmp_state, fake_codex_env_capture, monkeypatch):
    bin_path, capture_file = fake_codex_env_capture
    monkeypatch.setenv("CODEX_BIN", bin_path)
    monkeypatch.setenv("MY_SECRET_KEY", "should_not_appear")
    monkeypatch.setenv("NORMAL_VAR", "ok")
    codex.enable(True)
    codex.ask([{"role": "user", "content": "hi"}])
    captured = capture_file.read_text()
    assert "MY_SECRET_KEY" not in captured
    assert "NORMAL_VAR=ok" in captured


def test_jobs_research(tmp_state, fake_codex_success, monkeypatch):
    monkeypatch.setenv("CODEX_BIN", fake_codex_success)
    codex.enable(True)
    job_id = codex.submit("research", "test topic")
    import time
    time.sleep(0.5)
    res = codex.result(job_id)
    assert res["state"] == "done"
    assert "text" in res
    assert res["text"] == "Hello from codex"
    jobs = codex.jobs()
    assert len(jobs) == 1
    assert jobs[0]["id"] == job_id


def test_submit_bad_mode(tmp_state, fake_codex_success, monkeypatch):
    monkeypatch.setenv("CODEX_BIN", fake_codex_success)
    codex.enable(True)
    with pytest.raises(ValueError):
        codex.submit("badmode", "prompt")


def test_box_status_fake_run(monkeypatch):
    def fake_run(cmd, **kwargs):
        class R:
            returncode = 0
            stdout = "LoadState=loaded\nActiveState=active\n"
            stderr = ""
        return R()
    monkeypatch.setattr(box, "RUN", fake_run)
    st = box.status()
    assert st["installed"] is True
    assert st["active"] is True
    assert all(u["load"] == "loaded" and u["active"] == "active" for u in st["units"].values())


def test_box_status_not_installed(monkeypatch):
    def fake_run(cmd, **kwargs):
        class R:
            returncode = 1
            stdout = ""
            stderr = ""
        return R()
    monkeypatch.setattr(box, "RUN", fake_run)
    st = box.status()
    assert st["installed"] is False
    assert st["active"] is False


def test_box_start_stop_refuse_when_not_installed(monkeypatch):
    def fake_run(cmd, **kwargs):
        class R:
            returncode = 1
            stdout = ""
            stderr = ""
        return R()
    monkeypatch.setattr(box, "RUN", fake_run)
    with pytest.raises(BridgeError) as exc:
        box.start()
    assert exc.value.code == 2
    with pytest.raises(BridgeError) as exc:
        box.stop()
    assert exc.value.code == 2


def test_bridges_status(tmp_state, fake_codex_success, monkeypatch):
    monkeypatch.setenv("CODEX_BIN", fake_codex_success)
    codex.enable(True)

    def fake_run(cmd, **kwargs):
        class R:
            returncode = 0
            stdout = "LoadState=loaded\nActiveState=active\n"
            stderr = ""
        return R()
    monkeypatch.setattr(box, "RUN", fake_run)

    st = bridges_status()
    assert "codex" in st
    assert "box" in st
    assert st["codex"]["enabled"] is True
    assert st["box"]["installed"] is True