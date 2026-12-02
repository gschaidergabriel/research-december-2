"""In-app assistant: language, key refusal, read actions answered from the local DB, state changes only proposed."""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from omnipool import assistent, core  # noqa: E402
from test_deep import env  # noqa: E402,F401  (fixture)


@pytest.fixture
def c(tmp_path, monkeypatch):
    monkeypatch.setattr(core, "STATE", str(tmp_path))
    monkeypatch.setattr(core, "DB", str(tmp_path / "t.db"), raising=False)
    return core.db()


def stub(*answers):
    seen = []
    it = iter(answers)

    def ask(body, klasse):
        seen.append((body, klasse))
        return next(it), "prov/model"
    ask.seen = seen
    return ask


def test_language_and_secret_refusal(c):
    assert assistent.lang("Welche Keys sind kaputt?") == "de" and assistent.lang("Which keys are broken?") == "en"
    # Old test expected REFUSE behavior; now chat masks and continues
    ask = stub("Answer after masking", "Second answer")
    r = assistent.chat(c, [{"role": "user", "content": "mein key ist gsk_" + "a1" * 16}], ask)
    assert r["model"] == "prov/model" and r["reply"] == "Answer after masking"
    assert len(ask.seen) == 1
    # Check the model never saw the raw token
    body = ask.seen[0][0]
    for msg in body["messages"]:
        if msg["role"] == "user":
            assert "gsk_" not in msg["content"]
            assert "[key" in msg["content"]
    r = assistent.chat(c, [{"role": "user", "content": "here: sk-" + "x" * 30}], ask)
    assert r["reply"] == "Second answer" and "sk-" + "x" * 30 not in json.dumps(ask.seen[1][0])
    for ok in ("nvidia/nemotron-3-nano-omni-30b-a3b-reasoning is slow?", "Was ist mit mistral-large-4-1t-a52b-instruct-2512-preview?"):
        assert not assistent.SECRET.search(ok)                                                   # model names are not keys
    assert assistent.SECRET.search("token " + "AbC9" * 12) and assistent.SECRET.search("hash " + "a1" * 20)


def test_plain_answer_uses_german_class_and_hides_nothing_secret(c):
    ask = stub("Hallo, alles gut.")
    r = assistent.chat(c, [{"role": "user", "content": "Wie geht es dem Pool?"}], ask)
    assert r["reply"] == "Hallo, alles gut." and r["model"] == "prov/model" and r["proposal"] is None and ask.seen[0][1] == "de"
    sysmsg = ask.seen[0][0]["messages"][0]["content"]
    assert "LIVE STATE" in sysmsg and "MANUAL" in sysmsg and "German" in sysmsg


def test_read_action_is_answered_from_local_data(c):
    ask = stub('Ich schaue nach.\nACTION: {"do": "best", "args": {"klasse": "code"}}', "Fertig: kein Modell.")
    r = assistent.chat(c, [{"role": "user", "content": "Welches Modell ist das beste fuer Code?"}], ask)
    assert r["reply"] == "Fertig: kein Modell." and len(ask.seen) == 2 and "RESULT of best" in ask.seen[1][0]["messages"][-1]["content"] and "ACTION" not in r["reply"]


def test_state_change_is_only_proposed(c):
    r = assistent.chat(c, [{"role": "user", "content": "scan now"}], stub('OK.\nACTION: {"do": "scan", "args": {}}'))
    assert r["proposal"] == {"api": "lauf", "body": {}, "label": "scan"} and r["reply"] == "OK."
    r = assistent.chat(c, [{"role": "user", "content": "stop everything"}], stub('ACTION: {"do": "stop_all"}'))
    assert r["proposal"]["api"] == "aus" and r["proposal"]["body"] == {"aus": True}
    r = assistent.chat(c, [{"role": "user", "content": "open settings"}], stub('ACTION: {"do": "open", "args": {"tab": "Settings"}}'))
    assert r["proposal"] == {"tab": "Settings", "label": "Settings"}


def test_unknown_or_hostile_action_is_ignored(c):
    for a in ('ACTION: {"do": "delete_keys", "args": {}}', 'ACTION: {"do": "open", "args": {"tab": "../../etc"}}', "ACTION: not json {"):
        r = assistent.chat(c, [{"role": "user", "content": "do it"}], stub("x\n" + a))
        assert r["proposal"] is None


def test_bad_input_and_endpoint(env):
    with pytest.raises(ValueError):
        assistent.chat(None, [{"role": "assistant", "content": "hi"}], None)
    # New behavior: chat masks the key and continues, doesn't refuse
    c_, _h, r = env.req("POST", "/api/chat", {"messages": [{"role": "user", "content": "token nvapi-" + "z" * 30}]}, {"X-Omnipool": "1"})
    assert c_ == 200 and r["model"] is not None  # model is called with masked content
    c_, _h, r = env.req("POST", "/api/chat", {"messages": []}, {"X-Omnipool": "1"})
    assert c_ == 400


def test_find_api_reads_the_local_index(c, monkeypatch):
    from omnipool import radar
    monkeypatch.setattr(radar, "suche", lambda cc, q, n, z: {"apis": [{"name": "OCR.space", "beschr": "ocr pdf", "auth": "apiKey", "sicher": {"urteil": "unauffaellig"}}]})
    ask = stub('ACTION: {"do": "find_api", "args": {"q": "ocr"}}', "OCR.space passt.")
    r = assistent.chat(c, [{"role": "user", "content": "free ocr api?"}], ask)
    assert r["reply"] == "OCR.space passt." and "OCR.space" in ask.seen[1][0]["messages"][-1]["content"]


def test_read_then_task_in_one_message(c):
    ask = stub('ACTION: {"do": "best", "args": {"klasse": "de"}}', 'Erst die Antwort.\nACTION: {"do": "scan", "args": {}}')
    r = assistent.chat(c, [{"role": "user", "content": "Bestes Modell fuer Deutsch und dann scannen"}], ask)
    assert r["reply"] == "Erst die Antwort." and r["proposal"]["api"] == "lauf"
    ask = stub('ACTION: {"do": "best"}', 'x\nACTION: {"do": "status"}')                      # a chained read is ignored, no loop
    r = assistent.chat(c, [{"role": "user", "content": "best?"}], ask)
    assert r["proposal"] is None and len(ask.seen) == 2
    r = assistent.chat(c, [{"role": "user", "content": "hi"}], stub("no action at all"))      # plain text must not crash
    assert r["reply"] == "no action at all" and r["proposal"] is None


def test_no_model_reachable_explains_itself(c):
    r = assistent.chat(c, [{"role": "user", "content": "hello there"}], lambda body, k: (None, []))
    assert r["model"] is None and "No key added yet" in r["reply"]
    r = assistent.chat(c, [{"role": "user", "content": "hallo, wie geht es dir"}], lambda body, k: (None, ["nvidia: HTTP 500"]))
    assert "nvidia: HTTP 500" in r["reply"] and r["reply"].startswith("Kein freies Modell")


def test_key_intake_no_secret(c):
    """key_intake returns None when no secret in text."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    def check(hint, tok):
        return {"ok": True, "provider": "groq", "hash8": "abcd1234", "modelle": 11, "status": 200, "fehler": None, "unbekannt": False}
    def save(provider, tok):
        return {"slot": "GROQ5_API_KEY", "hash8": "abcd1234", "duplicate": False}
    result = assistent.key_intake("hello world", "en", check, save, provider_ids)
    assert result is None


def test_key_intake_key_only_message(c):
    """A key-only message returns masked without the raw token, rest False."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "gsk_" + "a" * 16
    expected_hash = core.token_hash(tok)
    captured = {}
    def check(hint, tok_in):
        captured["hint"] = hint
        captured["tok"] = tok_in
        return {"ok": True, "provider": "groq", "hash8": expected_hash, "modelle": 11, "status": 200, "fehler": None, "unbekannt": False}
    def save(provider, tok_in):
        return {"slot": "GROQ5_API_KEY", "hash8": expected_hash, "duplicate": False}
    result = assistent.key_intake(tok, "en", check, save, provider_ids)
    assert result is not None
    assert tok not in result["masked"]
    assert f"[key ••••{expected_hash}]" in result["masked"]
    assert result["rest"] is False
    assert len(result["results"]) == 1
    assert result["results"][0]["ok"] is True
    assert result["results"][0]["provider"] == "groq"
    assert result["results"][0]["hash8"] == expected_hash
    assert result["results"][0]["slot"] == "GROQ5_API_KEY"
    assert result["results"][0]["duplicate"] is False
    assert result["results"][0]["modelle"] == 11
    assert result["results"][0]["fehler"] is None
    assert "checked and saved" in result["reply"].lower()
    assert "never went to a model" in result["reply"].lower()
    assert captured["hint"] == "auto"  # no provider mentioned
    assert captured["tok"] == tok


def test_key_intake_provider_hint(c):
    """A message 'groq: gsk_...' passes hint 'groq'."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "gsk_" + "b" * 16
    captured = {}
    def check(hint, tok_in):
        captured["hint"] = hint
        return {"ok": True, "provider": "groq", "hash8": "efgh5678", "modelle": 11, "status": 200, "fehler": None, "unbekannt": False}
    def save(provider, tok_in):
        return {"slot": "GROQ6_API_KEY", "hash8": "efgh5678", "duplicate": False}
    result = assistent.key_intake(f"groq: {tok}", "en", check, save, provider_ids)
    assert result is not None
    assert captured["hint"] == "groq"


def test_key_intake_duplicate(c):
    """Duplicate key returns duplicate=True in results."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "gsk_" + "c" * 16
    def check(hint, tok_in):
        return {"ok": True, "provider": "groq", "hash8": "ijkl9012", "modelle": 11, "status": 200, "fehler": None, "unbekannt": False}
    def save(provider, tok_in):
        return {"slot": "GROQ_API_KEY", "hash8": "ijkl9012", "duplicate": True}
    result = assistent.key_intake(tok, "en", check, save, provider_ids)
    assert result is not None
    assert len(result["results"]) == 1
    assert result["results"][0]["ok"] is True
    assert result["results"][0]["duplicate"] is True
    assert "already stored" in result["reply"].lower() or "schon gespeichert" in result["reply"].lower()


def test_key_intake_rejected(c):
    """Rejected key (check fails) returns ok=False with fehler."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "gsk_" + "d" * 16
    def check(hint, tok_in):
        return {"ok": False, "provider": "auto", "hash8": "mnop3456", "modelle": 0, "status": 401, "fehler": "refused: wrong or revoked token", "unbekannt": False}
    def save(provider, tok_in):
        raise AssertionError("save should not be called for rejected key")
    result = assistent.key_intake(tok, "en", check, save, provider_ids)
    assert result is not None
    assert len(result["results"]) == 1
    assert result["results"][0]["ok"] is False
    assert result["results"][0]["fehler"] == "refused: wrong or revoked token"
    assert "rejected" in result["reply"].lower() or "abgelehnt" in result["reply"].lower()


def test_key_intake_unknown_provider(c):
    """Unknown provider returns unknown=True and asks to name provider."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "sk-" + "e" * 30  # generic prefix not matching any provider
    def check(hint, tok_in):
        return {"ok": False, "provider": "auto", "hash8": "qrst7890", "modelle": 0, "status": 0, "fehler": "cannot tell the provider from the prefix: choose one", "unbekannt": True}
    def save(provider, tok_in):
        raise AssertionError("save should not be called for unknown provider")
    result = assistent.key_intake(tok, "en", check, save, provider_ids)
    assert result is not None
    assert len(result["results"]) == 1
    assert result["results"][0]["ok"] is False
    assert result["results"][0]["unbekannt"] is True
    assert "unknown provider" in result["reply"].lower() or "anbieter unbekannt" in result["reply"].lower()


def test_key_intake_multiple_keys_max_five(c):
    """Max 5 keys are checked, rest ignored."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    toks = [f"gsk_{chr(97+i)*16}" for i in range(7)]  # 7 keys
    text = " ".join(toks)
    check_count = {"n": 0}
    def check(hint, tok_in):
        check_count["n"] += 1
        return {"ok": True, "provider": "groq", "hash8": "hash8", "modelle": 11, "status": 200, "fehler": None, "unbekannt": False}
    def save(provider, tok_in):
        return {"slot": "GROQ_API_KEY", "hash8": "hash8", "duplicate": False}
    result = assistent.key_intake(text, "en", check, save, provider_ids)
    assert result is not None
    assert check_count["n"] == 5  # only first 5 checked
    assert len(result["results"]) == 5


def test_key_intake_check_exception_becomes_rejected(c):
    """Exception in check becomes a rejected item (no token in error)."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "gsk_" + "f" * 16
    def check(hint, tok_in):
        raise ValueError("network error")
    def save(provider, tok_in):
        raise AssertionError("save should not be called")
    result = assistent.key_intake(tok, "en", check, save, provider_ids)
    assert result is not None
    assert len(result["results"]) == 1
    assert result["results"][0]["ok"] is False
    assert result["results"][0]["fehler"] == "ValueError"
    assert tok not in result["reply"]


def test_key_intake_save_exception_becomes_rejected(c):
    """Exception in save becomes a rejected item."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "gsk_" + "g" * 16
    def check(hint, tok_in):
        return {"ok": True, "provider": "groq", "hash8": "hash8", "modelle": 11, "status": 200, "fehler": None, "unbekannt": False}
    def save(provider, tok_in):
        raise IOError("disk full")
    result = assistent.key_intake(tok, "en", check, save, provider_ids)
    assert result is not None
    assert len(result["results"]) == 1
    assert result["results"][0]["ok"] is False
    # IOError is a subclass of OSError in Python 3, so type(e).__name__ is "OSError"
    assert result["results"][0]["fehler"] in ("IOError", "OSError")
    assert tok not in result["reply"]


def test_chat_masks_secret_in_history(c):
    """chat() with a secret in an older user message sends masked message to model, raw token never appears."""
    seen_bodies = []
    def ask(body, klasse):
        seen_bodies.append(body)
        return "Answer from model", "prov/model"
    tok = "gsk_" + "h" * 16
    messages = [
        {"role": "user", "content": f"Here is my key: {tok}"},
        {"role": "assistant", "content": "OK"},
        {"role": "user", "content": "Now answer my question please"}
    ]
    r = assistent.chat(c, messages, ask)
    assert r["model"] == "prov/model"
    assert r["reply"] == "Answer from model"
    # Check that the model never saw the raw token
    for body in seen_bodies:
        for msg in body["messages"]:
            content = msg.get("content", "")
            if msg["role"] == "user":
                assert tok not in content, f"Raw token found in user message sent to model: {content}"
                # The masked version should be there (for the first message)
                if "Here is my key" in content:
                    assert "[key" in content


def test_chat_masks_multiple_secrets(c):
    """Multiple secrets in history are all masked."""
    seen_bodies = []
    def ask(body, klasse):
        seen_bodies.append(body)
        return "Done", "prov/model"
    tok1 = "gsk_" + "i" * 16
    tok2 = "sk-" + "j" * 30
    messages = [
        {"role": "user", "content": f"Key1: {tok1} and Key2: {tok2}"},
        {"role": "user", "content": "What do you think?"}
    ]
    r = assistent.chat(c, messages, ask)
    for body in seen_bodies:
        for msg in body["messages"]:
            content = msg.get("content", "")
            assert tok1 not in content
            assert tok2 not in content


def test_key_intake_rest_true_when_meaningful_text_remains(c):
    """rest=True when at least 3 words of 3+ letters remain after removing keys."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "gsk_" + "k" * 16
    def check(hint, tok_in):
        return {"ok": True, "provider": "groq", "hash8": "hash8", "modelle": 11, "status": 200, "fehler": None, "unbekannt": False}
    def save(provider, tok_in):
        return {"slot": "GROQ_API_KEY", "hash8": "hash8", "duplicate": False}
    # 3 words of 3+ letters
    result = assistent.key_intake(f"Please save this key {tok} for me now", "en", check, save, provider_ids)
    assert result["rest"] is True
    # Only 2 words of 3+ letters
    result = assistent.key_intake(f"Save {tok} now", "en", check, save, provider_ids)
    assert result["rest"] is False


def test_key_intake_german_reply(c):
    """Reply is in German when la=='de'."""
    provider_ids = ["groq", "nvidia", "openrouter"]
    tok = "gsk_" + "l" * 16
    def check(hint, tok_in):
        return {"ok": True, "provider": "groq", "hash8": "abcd1234", "modelle": 11, "status": 200, "fehler": None, "unbekannt": False}
    def save(provider, tok_in):
        return {"slot": "GROQ5_API_KEY", "hash8": "abcd1234", "duplicate": False}
    result = assistent.key_intake(tok, "de", check, save, provider_ids)
    assert "geprüft und gespeichert" in result["reply"] or "schon gespeichert" in result["reply"]
    assert "nie an ein modell" in result["reply"].lower() or "nicht an ein modell" in result["reply"].lower()


def test_chat_no_longer_refuses_but_masks(c):
    """The old REFUSE behavior is gone; chat now masks and continues."""
    seen_bodies = []
    def ask(body, klasse):
        seen_bodies.append(body)
        return "I see your key was masked", "prov/model"
    tok = "nvapi-" + "m" * 30
    messages = [{"role": "user", "content": f"My key: {tok}"}]
    r = assistent.chat(c, messages, ask)
    assert r["model"] == "prov/model"
    assert r["reply"] == "I see your key was masked"
    # Ensure the model got the masked version
    for body in seen_bodies:
        for msg in body["messages"]:
            if msg["role"] == "user":
                assert tok not in msg["content"]
                assert "[key" in msg["content"]


def test_architecture_is_in_the_prompt_and_stray_action_lines_are_hidden(c):
    s = assistent.system(c, core.settings(), "en")
    for must in ("Switchyard", "smallH", "Grok2API", "20 in parallel", "/v1/messages"):
        assert must in s
    assert "Switchyard" in assistent.TABS and "Grok2API" in assistent.TABS
    r = assistent.chat(c, [{"role": "user", "content": "how does it work?"}], stub("It routes.\nACTION: status"))
    assert "ACTION" not in r["reply"] and r["proposal"] is None
