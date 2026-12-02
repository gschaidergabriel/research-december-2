"""Tests for the smallH frame calibration in entitaet.py."""
import json
import os
import sys
import time

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from omnipool import entitaet, core  # noqa: E402

P, M, K = "pp", "mm", "json"


@pytest.fixture
def c(tmp_path, monkeypatch):
    monkeypatch.setattr(core, "STATE", str(tmp_path))
    monkeypatch.setattr(core, "DB", str(tmp_path / "t.db"), raising=False)
    return core.db()


def _sonde(c, oks, klasse=K):
    t = (c.execute("SELECT MAX(ts) FROM sonde").fetchone()[0] or time.time() - 1000) + 1
    for i, ok in enumerate(oks):  # oks: oldest first, strictly newer than existing rows
        c.execute("INSERT INTO sonde VALUES(?,?,?,?,?,?,?,?)", (t + i, P, M, klasse, ok, 1.0, 200, None))
    c.commit()


def _calls():
    box = []

    def runner(result):
        def run(frame):
            box.append(frame)
            if isinstance(result, Exception):
                raise result
            return result
        return run
    return box, runner


def test_adopt_on_two_of_two(c):
    parent = entitaet.holen(c, P, M)
    _sonde(c, [1, 0, 0])
    box, r = _calls()
    res = entitaet.kalibriere(c, P, M, K, r(True))
    assert res and res["adopted"] == 0
    assert box == [entitaet.FRAMES[K][0]] * 2
    new = entitaet.holen(c, P, M)
    assert new["id"] == res["id"] and new["parent"] == parent["id"]
    assert new["hash"] != parent["hash"]
    assert entitaet.rahmen_fuer(c, P, M, K) == entitaet.FRAMES[K][0]
    st = c.execute("SELECT state FROM ent WHERE id=?", (parent["id"],)).fetchone()[0]
    assert st == "abgeloest"
    assert c.execute("SELECT COUNT(*) FROM ent_kal").fetchone()[0] == 1


def test_one_of_two_no_adoption(c):
    entitaet.holen(c, P, M)
    _sonde(c, [0, 0, 0])
    seq = iter([True, False, True, False])
    res = entitaet.kalibriere(c, P, M, K, lambda f: next(seq))
    assert res is None
    assert entitaet.rahmen_fuer(c, P, M, K) == ""
    assert c.execute("SELECT COUNT(*) FROM ent_kal").fetchone()[0] == 2
    assert c.execute("SELECT COUNT(*) FROM ent").fetchone()[0] == 1


def test_precondition_needs_two_failures(c):
    entitaet.holen(c, P, M)
    _sonde(c, [1, 1, 0])
    box, r = _calls()
    assert entitaet.kalibriere(c, P, M, K, r(True)) is None
    assert box == []


def test_24h_limit(c):
    entitaet.holen(c, P, M)
    _sonde(c, [0, 0, 0])
    box, r = _calls()
    assert entitaet.kalibriere(c, P, M, K, r(False)) is None
    n = len(box)
    assert n == 4
    assert entitaet.kalibriere(c, P, M, K, r(True)) is None
    assert len(box) == n
    later = time.time() + 90000
    assert entitaet.kalibriere(c, P, M, K, r(True), now=later)["adopted"] == 0


def test_fork_budget(c):
    entitaet.holen(c, P, M)
    _sonde(c, [0, 0, 0])
    for i in range(2):
        c.execute("INSERT INTO ent(id,parent,root,kind,provider,model,gen,cfg,cfg_hash,state,born,note) "
                  "VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                  ("x%d" % i, None, "x", "fork", P, M, 2, "{}", "h", "zurueck", time.time(), "FORK x"))
    c.commit()
    box, r = _calls()
    assert entitaet.kalibriere(c, P, M, K, r(True)) is None
    assert box == []


def test_rollback_restores_parent(c):
    parent = entitaet.holen(c, P, M)
    _sonde(c, [0, 0, 0])
    _, r = _calls()
    assert entitaet.kalibriere(c, P, M, K, r(True))
    _sonde(c, [0, 1])
    assert entitaet.ueberwache(c, P, M, K, False) is False  # newest row ok -> keep
    _sonde(c, [0, 0])
    assert entitaet.ueberwache(c, P, M, K, False) is True
    back = entitaet.holen(c, P, M)
    assert back["id"] == parent["id"] and back["hash"] == parent["hash"]
    assert entitaet.rahmen_fuer(c, P, M, K) == ""
    assert entitaet.ueberwache(c, P, M, K, True) is False


def test_ueberwache_single_failure(c):
    entitaet.holen(c, P, M)
    _sonde(c, [0, 0, 0])
    _, r = _calls()
    assert entitaet.kalibriere(c, P, M, K, r(True))
    _sonde(c, [1, 0])
    assert entitaet.ueberwache(c, P, M, K, False) is False
    assert entitaet.rahmen_fuer(c, P, M, K) == entitaet.FRAMES[K][0]


def test_rahme_body():
    body = {"model": "m", "stream": True, "max_tokens": 5, "messages": [{"role": "user", "content": "hi"}]}
    assert entitaet.rahme_body(body, "") is body
    out = entitaet.rahme_body(body, "F")
    assert out["messages"][0] == {"role": "system", "content": "F"}
    assert out["messages"][1]["content"] == "hi"
    assert (out["model"], out["stream"], out["max_tokens"]) == ("m", True, 5)
    assert len(body["messages"]) == 1  # not mutated
    withsys = {"messages": [{"role": "system", "content": "S"}, {"role": "user", "content": "u"}]}
    out2 = entitaet.rahme_body(withsys, "F")
    assert out2["messages"][0]["content"].startswith("S") and out2["messages"][0]["content"].endswith("F")
    assert withsys["messages"][0]["content"] == "S"


def test_mit_rahmen():
    assert entitaet.mit_rahmen("q", "") == "q"
    assert entitaet.mit_rahmen("q", "F") == "F\n\nq"


def test_runner_exception_counts_as_fail(c):
    entitaet.holen(c, P, M)
    _sonde(c, [0, 0, 0])
    _, r = _calls()
    assert entitaet.kalibriere(c, P, M, K, r(RuntimeError("boom"))) is None
    rows = c.execute("SELECT passes, tries FROM ent_kal").fetchall()
    assert rows == [(0, 2), (0, 2)]
