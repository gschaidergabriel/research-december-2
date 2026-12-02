"""Tests for entitaet.py - smallH entity layer for API-OMNI-BRAIN."""
import json
import os
import sys
import time

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from omnipool import entitaet, core  # noqa: E402


@pytest.fixture
def c(tmp_path, monkeypatch):
    """Database fixture like test_assistent.py."""
    monkeypatch.setattr(core, "STATE", str(tmp_path))
    monkeypatch.setattr(core, "DB", str(tmp_path / "t.db"), raising=False)
    return core.db()


def _obs(c, ent, ok, lat, status):
    c.execute("INSERT INTO ent_obs VALUES(?,?,?,?,?,?,?)", (time.time() + 1, ent, "t", int(ok), lat, status, 0 if ok else 1))
    c.commit()


def test_mint():
    """Test mint(): clay_ prefix, length 31, unique, time-sortable."""
    # Check prefix and length
    id1 = entitaet.mint()
    assert id1.startswith("clay_")
    assert len(id1) == 31
    
    # Check uniqueness
    id2 = entitaet.mint()
    assert id1 != id2
    
    # Check time-sortable (later mints are greater as strings)
    import time as _t
    _t.sleep(0.003)
    id3 = entitaet.mint()
    assert id3 > id2  # Newer should be greater
    
    # Check time-sorting with small delay
    time.sleep(0.002)  # 2ms
    id4 = entitaet.mint()
    assert id4 > id3


def test_holen_creates_once_and_survives_restart(c):
    """Test holen creates once, survives reopening db."""
    p, m = "test_provider", "test_model"
    
    # First call creates entity
    ent1 = entitaet.holen(c, p, m)
    assert ent1["id"] is not None
    assert ent1["provider"] == p
    assert ent1["model"] == m
    assert ent1["state"] == "aktiv"
    assert ent1["cfg"]["timeout"] == 120
    
    # Second call returns same entity
    ent2 = entitaet.holen(c, p, m)
    assert ent2["id"] == ent1["id"]
    
    # Test survives restart (new connection)
    c2 = core.db()
    ent3 = entitaet.holen(c2, p, m)
    assert ent3["id"] == ent1["id"]
    c2.close()


def test_100_puls_calls_with_observations(c):
    """Test 100 puls() calls with observations, no network/LLM."""
    p, m = "test_provider", "test_model"
    
    # Create entity and make observations
    ent = entitaet.holen(c, p, m)
    entity_id = ent["id"]
    
    # Make 100 observations (waehle sets up thread-local)
    for i in range(100):
        ent_id, cfg = entitaet.waehle(c, p, m)
        entitaet.beobachte(c, p, m, "test_class", ok=True, lat=0.1, status=200)
    
    # Run puls 100 times
    for _ in range(100):
        actions = entitaet.puls(c)
        # Should not crash and should run without network calls
        assert isinstance(actions, list)
    
    # Check state persisted
    stats = entitaet.stats(c, entity_id)
    assert stats["n"] == 100
    assert stats["success"] == 1.0
    
    # Check no urllib import (simple assertion that it runs)
    assert not hasattr(entitaet, "urllib")


def test_fork_behavior(c):
    """Test forking: 40 bad observations -> canary created, second puls doesn't fork again."""
    p, m = "test_provider", "test_model"
    
    # Create entity with timeout 120
    ent = entitaet.holen(c, p, m)
    entity_id = ent["id"]
    
    # Make 40 bad observations (ok=0, timeout=1)
    for i in range(40):
        ent_id, cfg = entitaet.waehle(c, p, m)
        entitaet.beobachte(c, p, m, "test_class", ok=False, lat=150, status=504)
    
    # First puls should fork
    actions = entitaet.puls(c)
    fork_actions = [a for a in actions if a[0] == "fork"]
    assert len(fork_actions) == 1
    canary_id = fork_actions[0][1]
    
    # Check canary created
    canary = c.execute("SELECT id, cfg, state FROM ent WHERE id=?", (canary_id,)).fetchone()
    assert canary is not None
    assert canary[2] == "kanarie"
    canary_cfg = json.loads(canary[1])
    assert canary_cfg["timeout"] == 180  # 120 * 1.5
    
    # Second puls should not fork again (canary exists)
    actions2 = entitaet.puls(c)
    fork_actions2 = [a for a in actions2 if a[0] == "fork"]
    assert len(fork_actions2) == 0


def test_canary_promotion(c):
    """Test canary promotion: good observations promote canary to active."""
    p, m = "test_provider", "test_model"
    
    # Create parent entity
    parent = entitaet.holen(c, p, m)
    parent_id = parent["id"]
    
    # Create canary manually
    canary_id = entitaet.mint()
    canary_cfg = {"timeout": 180}
    canary_cfg_hash = entitaet.cfg_hash(canary_cfg)
    
    c.execute("""
    INSERT INTO ent(id, parent, root, kind, provider, model, gen, cfg, cfg_hash, state, born, note)
    VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (canary_id, parent_id, parent["root"], "fork", p, m, 2, 
          json.dumps(canary_cfg), canary_cfg_hash, "kanarie", time.time(), "test canary"))
    c.commit()
    
    # Give canary 25 good observations
    for i in range(25):
        _obs(c, canary_id, True, 0.1, 200)
    
    # Give parent some bad observations
    for i in range(10):
        _obs(c, parent_id, False, 150, 504)
    
    # Puls should promote canary
    actions = entitaet.puls(c)
    promote_actions = [a for a in actions if a[0] == "promote"]
    assert len(promote_actions) == 1
    assert promote_actions[0][1] == canary_id
    
    # Check state changes
    parent_state = c.execute("SELECT state FROM ent WHERE id=?", (parent_id,)).fetchone()[0]
    canary_state = c.execute("SELECT state FROM ent WHERE id=?", (canary_id,)).fetchone()[0]
    assert parent_state == "abgeloest"
    assert canary_state == "aktiv"
    
    # holen should now return the promoted canary
    new_ent = entitaet.holen(c, p, m)
    assert new_ent["id"] == canary_id
    assert new_ent["cfg"]["timeout"] == 180


def test_rollback_behavior(c):
    """Test rollback: canary with all failing observations rolls back."""
    p, m = "test_provider", "test_model"
    
    # Create parent entity
    parent = entitaet.holen(c, p, m)
    parent_id = parent["id"]
    parent_cfg_hash = parent["hash"]
    
    # Create canary
    canary_id = entitaet.mint()
    canary_cfg = {"timeout": 180}
    canary_cfg_hash = entitaet.cfg_hash(canary_cfg)
    
    c.execute("""
    INSERT INTO ent(id, parent, root, kind, provider, model, gen, cfg, cfg_hash, state, born, note)
    VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (canary_id, parent_id, parent["root"], "fork", p, m, 2, 
          json.dumps(canary_cfg), canary_cfg_hash, "kanarie", time.time(), "test canary"))
    c.commit()
    
    # Give canary 25 bad observations
    for i in range(25):
        _obs(c, canary_id, False, 150, 504)
    
    # Puls should rollback canary
    actions = entitaet.puls(c)
    rollback_actions = [a for a in actions if a[0] == "rollback"]
    assert len(rollback_actions) == 1
    assert rollback_actions[0][1] == canary_id
    
    # Check rollback
    canary_state = c.execute("SELECT state FROM ent WHERE id=?", (canary_id,)).fetchone()[0]
    assert canary_state == "zurueck"
    
    # holen should still return parent with same config
    current_ent = entitaet.holen(c, p, m)
    assert current_ent["id"] == parent_id
    assert current_ent["hash"] == parent_cfg_hash


def test_waehle_and_timeout_fuer(c):
    """Test waehle with random selection and timeout_fuer clamping."""
    p, m = "test_provider", "test_model"
    
    # Create entity with high timeout
    ent = entitaet.holen(c, p, m)
    entity_id = ent["id"]
    
    # Update timeout to very high value
    high_timeout = 9999
    c.execute("UPDATE ent SET cfg=? WHERE id=?", (json.dumps({"timeout": high_timeout}), entity_id))
    c.commit()
    
    # Test waehle with deterministic random
    # rnd=0.0 should return canary (if exists), else active
    ent_id1, cfg1 = entitaet.waehle(c, p, m, rnd=lambda: 0.0)
    assert ent_id1 == entity_id  # No canary, returns active
    
    # Create canary
    canary_id = entitaet.mint()
    canary_cfg = {"timeout": 180}
    canary_cfg_hash = entitaet.cfg_hash(canary_cfg)
    
    c.execute("""
    INSERT INTO ent(id, parent, root, kind, provider, model, gen, cfg, cfg_hash, state, born, note)
    VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (canary_id, entity_id, ent["root"], "fork", p, m, 2, 
          json.dumps(canary_cfg), canary_cfg_hash, "kanarie", time.time(), "test canary"))
    c.commit()
    
    # Now rnd=0.0 should return canary
    ent_id2, cfg2 = entitaet.waehle(c, p, m, rnd=lambda: 0.0)
    assert ent_id2 == canary_id
    assert cfg2["timeout"] == 180
    
    # rnd=0.99 should return active
    ent_id3, cfg3 = entitaet.waehle(c, p, m, rnd=lambda: 0.99)
    assert ent_id3 == entity_id
    assert cfg3["timeout"] == high_timeout
    
    # Test timeout_fuer clamping
    timeout_stream = entitaet.timeout_fuer(c, p, m, stream=True)
    assert timeout_stream == 60
    
    timeout_non_stream = entitaet.timeout_fuer(c, p, m, stream=False)
    assert timeout_non_stream == 180  # Clamped from 9999 to TMAX


def test_beobachte_thread_local_and_closed_connection(c):
    """Test beobachte thread-local behavior and closed connection handling."""
    p1, m1 = "provider1", "model1"
    p2, m2 = "provider2", "model2"
    
    # Create entities
    ent1 = entitaet.holen(c, p1, m1)
    ent2 = entitaet.holen(c, p2, m2)
    
    # Set thread-local for ent1
    entitaet._thread_local.entity = (p1, m1, ent1["id"])
    
    # beobachte for different (p2, m2) should be no-op
    entitaet.beobachte(c, p2, m2, "test_class", ok=True, lat=0.1, status=200)
    
    # Check no observation recorded for ent2
    stats2 = entitaet.stats(c, ent2["id"])
    assert stats2["n"] == 0
    
    # Normal beobachte for ent1 should work
    entitaet.beobachte(c, p1, m1, "test_class", ok=True, lat=0.1, status=200)
    
    # Check observation recorded
    stats1 = entitaet.stats(c, ent1["id"])
    assert stats1["n"] == 1
    
    # Test closed connection (should not raise)
    c.close()
    entitaet.beobachte(c, p1, m1, "test_class", ok=True, lat=0.1, status=200)  # Should not raise

def test_first_contact_keeps_default_timeout(c):
    """a never-seen model must get the 120 s default (and a born entity), not the 20 s floor"""
    assert entitaet.timeout_fuer(c, "newp", "newm", False) == 120
    assert entitaet.holen(c, "newp", "newm")["gen"] == 1
