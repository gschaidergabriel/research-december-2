import importlib, pytest


def test_used_counts_calls_and_tokens(monkeypatch, tmp_path):
    monkeypatch.setenv("LAB_STUB", "1"); monkeypatch.setenv("LAB_OUT", str(tmp_path)); monkeypatch.delenv("LAB_TOKEN_CAP", raising=False)
    import omni
    o = importlib.reload(omni)
    o.ask("s", "u", "05", "t"); o.ask("s", "u", "05", "t")
    assert o.USED["calls"] == 2 and o.USED["tok"] > 0


def test_cap_stops_before_the_call(monkeypatch, tmp_path):
    monkeypatch.setenv("LAB_STUB", "1"); monkeypatch.setenv("LAB_OUT", str(tmp_path)); monkeypatch.setenv("LAB_TOKEN_CAP", "5")
    import omni
    o = importlib.reload(omni)
    with pytest.raises(o.Budget):
        o.ask("x" * 300, "y" * 300, "06", "t")
    assert o.USED["calls"] == 0
