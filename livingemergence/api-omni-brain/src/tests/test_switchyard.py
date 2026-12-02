"""Switchyard-style stage routing: signals from tool-result history, thresholds, holds, tier lists, config limits. No network."""
import json

import pytest

from omnipool import core, gehirn, switchyard as sy

CFG = dict(sy.DEFAULT)


def turn(name, args, result, i):
    """one assistant tool call plus its result in OpenAI format"""
    return [{"role": "assistant", "content": None, "tool_calls": [{"id": "c%d" % i, "type": "function", "function": {"name": name, "arguments": json.dumps(args)}}]},
            {"role": "tool", "tool_call_id": "c%d" % i, "content": result}]


def conv(*steps):
    msgs = [{"role": "user", "content": "fix the bug"}]
    for i, (n, a, r) in enumerate(steps):
        msgs += turn(n, a, r, i)
    return msgs


def decide(msgs, cfg=None, st=None, forced=None):
    return sy.entscheide(msgs, cfg or CFG, st if st is not None else {}, forced)


def test_no_history_follows_picker_default():
    assert decide(conv())[0] == "efficient"
    assert decide(conv(), {**CFG, "picker": "capable_first"})[0] == "capable"


def test_clean_writes_go_efficient_with_confidence():
    m = conv(("edit_file", {"path": "a.py"}, "ok"), ("write_file", {"path": "b.py"}, "ok"), ("edit_file", {"path": "c.py"}, "ok"))
    tier, why, conf, sg = decide(m)
    assert tier == "efficient" and why == "progress signals" and conf >= 0.5 and sg["clean"] == 1.0


def test_repeated_failures_and_critical_error_are_hard_capable():
    m = conv(*[("bash", {"command": "make"}, "make: *** error 2") for _ in range(3)])
    assert decide(m)[:2] == ("capable", "repeated failures or critical error")
    m = conv(("bash", {"command": "python x.py"}, "Traceback (most recent call last):\n  File ..."))
    assert decide(m)[0] == "capable"


def test_exploring_alone_is_ambiguous_but_with_an_error_it_escalates():
    reads = [("read_file", {"path": "f%d.py" % i}, "contents") for i in range(10)]
    tier, why, conf, sg = decide(conv(*reads))
    assert sg["exploring"] == 1.0 and 0.4 < conf < 0.5 and why == "ambiguous, picker default"     # one maxed signal is about 0.46: below the 0.5 threshold on purpose
    fails = [("bash", {"command": "pytest -k t%d" % i}, "1 failed, AssertionError") for i in range(2)]
    tier, why, conf, _sg = decide(conv(*fails, *reads), {**CFG, "window": 12})                    # the errors must still be inside the window
    assert tier == "capable" and why == "recovery signals" and conf >= 0.5


def test_read_tool_output_never_counts_as_an_error():
    m = conv(("read_file", {"path": "x"}, "Traceback (most recent call last): this is file content"), ("grep", {"q": "error"}, "error: error: error"))
    sg = sy.signale(sy.operationen(m), 8)
    assert sg["severity"] == 0 and not sg["hard"]


def test_passing_tests_pull_toward_efficient():
    m = conv(("bash", {"command": "pytest -q"}, "12 passed in 0.4s"), ("edit_file", {"path": "a"}, "ok"))
    sg = sy.signale(sy.operationen(m), 8)
    assert sg["tests_pass"] == 1.0 and decide(m)[0] == "efficient"


def test_capable_hold_keeps_the_tier_then_releases():
    st = {}
    bad = conv(("bash", {"command": "pytest"}, "Traceback (most recent call last):"))
    assert decide(bad, st=st)[0] == "capable"
    good = conv(("edit_file", {"path": "a"}, "ok"), ("edit_file", {"path": "b"}, "ok"), ("edit_file", {"path": "c"}, "ok"))
    assert decide(good, st=st)[:2] == ("capable", "hold")
    assert decide(good, st=st)[:2] == ("capable", "hold")
    assert decide(good, st=st)[0] == "efficient"                       # hold of 2 follow-up requests is used up


def test_pin_never_releases():
    cfg = {**CFG, "capable_hold": -1}
    st = {}
    decide(conv(("bash", {"command": "x"}, "Traceback (most recent call last):")), cfg, st)
    good = conv(("edit_file", {"path": "a"}, "ok"), ("edit_file", {"path": "b"}, "ok"))
    for _ in range(5):
        assert decide(good, cfg, st)[:2] == ("capable", "pinned")


def test_pinned_model_names_and_threshold():
    assert decide(conv(), forced=sy.NAMES["omnipool-switchyard-capable"])[0] == "capable"
    ambiguous = conv(("edit_file", {"path": "a"}, "ok"), ("read_file", {"path": "b"}, "x"), ("read_file", {"path": "c"}, "x"), ("bash", {"command": "ls"}, "a b"))
    assert decide(ambiguous, {**CFG, "threshold": 0.95})[1] == "ambiguous, picker default"


def test_config_is_clamped_and_persisted(tmp_path, monkeypatch):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    c = sy.save({"threshold": 5, "capable_hold": 999, "picker": "nonsense", "an": False, "evil": 1})
    assert c["threshold"] == 0.95 and c["capable_hold"] == 20 and c["picker"] == "efficient_first" and c["an"] is False and "evil" not in c
    assert sy.config() == c
    assert oct(__import__("os").stat(sy._file()).st_mode & 0o777) == "0o600"


def test_tiers_split_by_speed_within_spread(monkeypatch):
    pool = [(0.90, "a", "big", 12.0, 9), (0.85, "b", "quick", 1.5, 9), (0.80, "c", "mid", 4.0, 9), (0.30, "d", "weak", 0.5, 9), (0.88, "e", "unseen", 0.0, 0)]
    monkeypatch.setattr(gehirn, "pool", lambda c, k, n=6: pool)
    eff, cap = sy.tiers(None, "tool", 0.75)
    assert cap[0] == ("a", "big")
    assert eff[0] == ("b", "quick") and ("d", "weak") not in eff and eff.index(("e", "unseen")) > eff.index(("c", "mid"))


def test_plane_builds_failover_list_and_logs(monkeypatch, tmp_path):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    monkeypatch.setattr(gehirn, "pool", lambda c, k, n=6: [(0.9, "a", "big", 10.0, 5), (0.8, "b", "quick", 1.0, 5)])
    sy.SESS.clear()
    sy.save({"rotate": 1})                              # this test is about the tier order, rotation has its own test
    r = sy.plane(None, {"model": "omnipool-switchyard", "messages": conv()}, "test", "tool")
    assert r["info"]["tier"] == "efficient" and r["cands"][0] == ("b", "quick") and ("a", "big") in r["cands"]      # other tier follows as fallback
    r = sy.plane(None, {"model": "omnipool-switchyard-capable", "messages": conv()}, "test", "tool")
    assert r["cands"][0] == ("a", "big") and sy.headers(r["info"])["X-Switchyard-Tier"] == "capable"
    sy.save({"an": False})
    r = sy.plane(None, {"model": "omnipool-switchyard", "messages": conv()}, "test", "tool")
    assert r["info"]["reason"] == "pinned by model name" and r["info"]["tier"] == "efficient"


def test_sessions_are_separate_and_bounded():
    a = sy._session("app", [{"role": "user", "content": "task one"}], "")
    b = sy._session("app", [{"role": "user", "content": "task two"}], "")
    assert a != b and a == sy._session("app", [{"role": "user", "content": "task one"}], "") and sy._session("app", [], "S1") != a


def test_plane_over_a_real_ranking_db(tmp_path, monkeypatch):
    """gehirn.pool/kandidaten refactor: same ranking as before, tier lists come from the real class table"""
    import time
    monkeypatch.setattr(core, "DB", str(tmp_path / "w.db"))
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    monkeypatch.setattr(core, "tokens_of", lambda p: ["x"])
    gehirn.BREAKER.clear()
    c = core.db()
    for m, ok, n, lat in (("big", 10, 10, 20.0), ("quick", 9, 10, 1.0), ("weak", 2, 10, 0.5)):
        c.execute("INSERT INTO modell(provider, model, first_seen, faehigkeit, status) VALUES('nvidia',?,?,'chat','ok')", (m, time.time()))
        c.execute("INSERT INTO klasse(provider, model, klasse, ok_n, n, lat_sum, last_ts) VALUES('nvidia',?,'tool',?,?,?,?)", (m, ok, n, n * lat, time.time()))
    c.commit()
    assert {m for _p, m in gehirn.kandidaten(c, "tool", 6)} == {"big", "quick", "weak"}
    eff, cap = sy.tiers(c, "tool", 0.75)
    assert eff[0][1] == "quick" and ("nvidia", "weak") not in eff and ("nvidia", "weak") in cap
    st = sy.status(c)
    assert st["tiers"]["efficient"][0] == "nvidia/quick" and "omnipool-switchyard" in st["models"]


def test_compaction_forces_capable_only_while_fresh():
    summary = {"role": "user", "content": "This session is being continued from a previous conversation that ran out of context. Summary: ..."}
    fresh = [summary] + turn("edit_file", {"path": "a"}, "ok", 0)
    assert decide(fresh)[:2] == ("capable", "context was compacted")
    assert decide(fresh, {**CFG, "compaction_override": False})[1] != "context was compacted"
    old = [summary] + sum((turn("edit_file", {"path": "f%d" % i}, "ok", i) for i in range(4)), [])
    assert decide(old)[1] != "context was compacted"                        # three or more tool results since: the agent has rebuilt its context


def test_judge_urteil_and_prompt():
    assert sy.judge_urteil("EASY") == "efficient" and sy.judge_urteil("I think it is hard.") == "capable" and sy.judge_urteil("maybe") is None and sy.judge_urteil(None) is None
    p = sy.judge_prompt([{"role": "user", "content": "refactor the parser"}, {"role": "tool", "content": "ok"}])
    assert "refactor the parser" in p and "EASY or HARD" in p


def _ambiguous():
    return conv(("edit_file", {"path": "a"}, "ok"), ("read_file", {"path": "b"}, "x"), ("read_file", {"path": "c"}, "x"), ("bash", {"command": "ls"}, "a b"))


def test_judge_settles_ambiguous_turns_once_per_session(monkeypatch, tmp_path):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    monkeypatch.setattr(gehirn, "pool", lambda c, k, n=6: [(0.9, "a", "big", 10.0, 5), (0.8, "b", "quick", 1.0, 5)])
    sy.SESS.clear()
    sy.save({"threshold": 0.95, "judge": True})
    asked = []

    def judge(prompt, cands):
        asked.append(cands)
        return "HARD"
    body = {"model": "omnipool-switchyard", "messages": _ambiguous()}
    r = sy.plane(None, body, "t", "tool", "", judge)
    assert r["info"]["tier"] == "capable" and r["info"]["reason"] == "judge verdict (session)" and r["cands"][0] == ("a", "big")
    r = sy.plane(None, body, "t", "tool", "", judge)
    assert len(asked) == 1 and r["info"]["tier"] == "capable"              # the verdict is cached for the session
    sy.save({"judge": False})
    sy.SESS.clear()
    assert sy.plane(None, body, "t", "tool", "", judge)["info"]["reason"] == "ambiguous, picker default" and len(asked) == 1


def test_dead_or_slow_judge_falls_back_and_is_not_asked_again(monkeypatch, tmp_path):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    monkeypatch.setattr(gehirn, "pool", lambda c, k, n=6: [(0.9, "a", "big", 10.0, 5), (0.8, "b", "quick", 1.0, 5)])
    sy.SESS.clear()
    sy.save({"threshold": 0.95, "judge": True})
    n = []
    monkeypatch.setattr(sy, "_mit_frist", lambda fn, sek: (n.append(1), None)[1])          # simulates the 8 s timeout
    body = {"model": "omnipool-switchyard", "messages": _ambiguous()}
    for _ in range(3):
        r = sy.plane(None, body, "t", "tool", "", lambda p, c: "x")
    assert r["info"]["reason"] == "ambiguous, picker default" and len(n) == 1


def test_mit_frist_returns_none_on_timeout():
    import time
    assert sy._mit_frist(lambda: 5, 1) == 5
    t = time.time()
    assert sy._mit_frist(lambda: time.sleep(3), 0.2) is None and time.time() - t < 1


def test_signal_decision_clears_a_stale_judge_verdict(monkeypatch, tmp_path):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    monkeypatch.setattr(gehirn, "pool", lambda c, k, n=6: [(0.9, "a", "big", 10.0, 5), (0.8, "b", "quick", 1.0, 5)])
    sy.SESS.clear()
    sy.save({"threshold": 0.95, "judge": True})
    answers = iter(["EASY", "HARD"])
    judge = lambda p, c: next(answers)                                     # noqa: E731
    amb = {"model": "omnipool-switchyard", "messages": _ambiguous()}
    assert sy.plane(None, amb, "t", "tool", "S", judge)["info"]["tier"] == "efficient"
    boom = {"model": "omnipool-switchyard", "messages": conv(("bash", {"command": "x"}, "Traceback (most recent call last):"))}
    assert sy.plane(None, boom, "t", "tool", "S", judge)["info"]["tier"] == "capable"      # signals decide, verdict dropped
    sy.SESS["%s" % next(iter(sy.SESS))]["hold"] = None
    r = sy.plane(None, amb, "t", "tool", "S", judge)["info"]
    assert (r["reason"], r["tier"]) == ("judge verdict (session)", "capable")      # asked again, answers HARD this time


def test_judge_ttl_reasks_after_n_uses(monkeypatch, tmp_path):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    monkeypatch.setattr(gehirn, "pool", lambda c, k, n=6: [(0.9, "a", "big", 10.0, 5), (0.8, "b", "quick", 1.0, 5)])
    sy.SESS.clear()
    sy.save({"threshold": 0.95, "judge": True, "judge_ttl": 2})
    asked = []
    body = {"model": "omnipool-switchyard", "messages": _ambiguous()}
    for _ in range(5):
        sy.plane(None, body, "t", "tool", "T", lambda p, c: (asked.append(1), "EASY")[1])
    assert len(asked) == 3                                                  # each verdict serves 2 turns (the asking one and one more): asks at turns 1, 3, 5
    sy.save({"judge": True, "judge_ttl": 0})
    sy.SESS.clear()
    asked.clear()
    for _ in range(3):
        sy.plane(None, body, "t", "tool", "T", lambda p, c: (asked.append(1), "EASY")[1])
    assert len(asked) == 3                                                  # ttl 0 = every unsure turn


def test_weights_change_the_score_and_are_clamped(tmp_path, monkeypatch):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    sg = {"severity": 0.5, "spinning": 0.0, "exploring": 0.0, "production": 0.0, "clean": 0.0, "tests_pass": 0.0}
    assert sy.score(sg, {**sy.DEFAULT["weights"], "severity": 3.0}) > sy.score(sg)
    c = sy.save({"weights": {"severity": 99, "spinning": "x"}})
    assert c["weights"]["severity"] == 3.0 and c["weights"]["spinning"] == 1.0 and c["weights"]["production"] == 1.5


def test_trace_has_signals_even_for_held_turns_and_no_text(monkeypatch, tmp_path):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    monkeypatch.setattr(gehirn, "pool", lambda c, k, n=6: [(0.9, "a", "big", 10.0, 5), (0.8, "b", "quick", 1.0, 5)])
    sy.SESS.clear()
    bad = {"model": "omnipool-switchyard", "messages": conv(("bash", {"command": "secret-command"}, "Traceback (most recent call last): leak-me"))}
    sy.plane(None, bad, "t", "tool", "TR")
    r = sy.plane(None, bad, "t", "tool", "TR")
    assert r["info"]["reason"] == "hold" and r["info"]["signals"]["severity"] > 0
    sy.fertig(r["info"])
    line = open(tmp_path / "switchyard-trace.jsonl").read()
    assert "hold" in line and "secret-command" not in line and "leak-me" not in line and oct((tmp_path / "switchyard-trace.jsonl").stat().st_mode & 0o777) == "0o600"


def test_failed_fix_escalates_but_a_working_fix_does_not():
    fail = ("bash", {"command": "pytest -q"}, "1 failed, AssertionError")
    edit = ("edit_file", {"path": "a.py"}, "ok")
    worked = conv(fail, edit, ("bash", {"command": "pytest -q"}, "3 passed in 0.1s"))
    assert sy.signale(sy.operationen(worked), 8)["failed_fix"] == 0.0 and decide(worked)[0] == "efficient"
    broken = conv(fail, edit, ("bash", {"command": "pytest -q"}, "1 failed, AssertionError again"))
    tier, why, conf, sg = decide(broken)
    assert sg["failed_fix"] == 1.0 and tier == "capable" and why == "recovery signals"
    twice = conv(fail, ("bash", {"command": "pytest -q"}, "1 failed again"))
    assert sy.signale(sy.operationen(twice), 8)["failed_fix"] == 0.0        # a second failure without an edit in between is not a failed fix


def test_efficient_start_rotates_per_session_but_stays_stable(monkeypatch, tmp_path):
    monkeypatch.setattr(core, "DATA", str(tmp_path))
    monkeypatch.setattr(gehirn, "pool", lambda c, k, n=6: [(0.9, "a", "m1", 1.0, 5), (0.88, "b", "m2", 2.0, 5), (0.86, "c", "m3", 3.0, 5), (0.85, "d", "m4", 4.0, 5)])
    sy.SESS.clear()
    first = {}
    for i in range(12):
        body = {"model": "omnipool-switchyard", "messages": [{"role": "user", "content": "task number %d" % i}]}
        a = sy.plane(None, body, "test", "tool")["cands"]
        b = sy.plane(None, body, "test", "tool")["cands"]
        assert a == b                                   # same session -> same order
        assert sorted(a[:3]) == [("a", "m1"), ("b", "m2"), ("c", "m3")] and a[3] == ("d", "m4")
        first[i] = a[0]
    assert len(set(first.values())) == 3                # 12 sessions use all of the top three as their first choice
    monkeypatch.setattr(sy, "config", lambda: {**sy.DEFAULT, "rotate": 1})
    sy.SESS.clear()
    assert all(sy.plane(None, {"model": "omnipool-switchyard", "messages": [{"role": "user", "content": "t%d" % i}]}, "test", "tool")["cands"][0] == ("a", "m1") for i in range(6))
