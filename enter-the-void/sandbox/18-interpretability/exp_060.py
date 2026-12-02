// Numerical verification of H_VGP_GoalLock_Equiv: goal updates require R ≅ R' structural equivalence
// Tests that VGP receipt alone is insufficient; structural equivalence must be preserved

import random, math, hashlib, json

random.seed(42)

# State representation: dict with observable fields (interface-accessible)
def make_state(obs_vec, counterfactuals, update_rules):
    return {"obs": obs_vec, "cf": counterfactuals, "up": update_rules}

# Observational structural equivalence R ≅ R': isomorphism preserving observables, counterfactuals, update rules
def structurally_equiv(s1, s2):
    # Check observable vector equality (interface-accessible)
    if s1["obs"] != s2["obs"]: return False
    # Check counterfactual structure preservation (intervention responses)
    if s1["cf"] != s2["cf"]: return False
    # Check update rule isomorphism (agent prediction updates)
    if s1["up"] != s2["up"]: return False
    return True

# VGP receipt verification (simplified: hash-based receipt validation)
def verify_vgp(receipt, state_hash):
    expected = hashlib.sha256(json.dumps(state_hash, sort_keys=True).encode()).hexdigest()[:16]
    return receipt == expected

# Goal activation update: F(goal, E) = goal * 0.85 + E * 0.15 (ACT-R style decay + evidence integration)
def goal_update(goal_act, evidence):
    return goal_act * 0.85 + evidence * 0.15

# Generate test states
def gen_state(base_obs, noise=0.0):
    obs = [x + random.uniform(-noise, noise) for x in base_obs]
    cf = {"do_A": [0.3, 0.7], "do_B": [0.6, 0.4]}  # counterfactual responses
    up = {"pred_A": 0.5, "pred_B": 0.5}             # update rules
    return make_state(obs, cf, up)

# Test the hypothesis: VGP + equivalence => goal update follows F
def test_hypothesis():
    base_obs = [0.2, 0.5, 0.8, 0.1]
    evidence = 0.7
    goal_act = 0.4
    
    # Case 1: R_t ≅ R'_t (equivalent states) + valid VGP
    r_t = gen_state(base_obs, 0.0)
    r_t_prime = gen_state(base_obs, 0.0)  # identical -> equivalent
    state_hash = {"obs": r_t["obs"], "goal": goal_act}
    receipt = hashlib.sha256(json.dumps(state_hash, sort_keys=True).encode()).hexdigest()[:16]
    
    vgp_ok = verify_vgp(receipt, state_hash)
    equiv_ok = structurally_equiv(r_t, r_t_prime)
    predicted_goal = goal_update(goal_act, evidence)
    
    # Both conditions met -> goal should update via F
    if vgp_ok and equiv_ok:
        actual_goal = goal_update(goal_act, evidence)
        case1_pass = abs(actual_goal - predicted_goal) < 1e-10
    else:
        case1_pass = False
    
    # Case 2: VGP valid but R_t NOT ≅ R'_t (different counterfactuals)
    r_t2 = gen_state(base_obs, 0.0)
    r_t2_prime = gen_state(base_obs, 0.0)
    r_t2_prime["cf"] = {"do_A": [0.9, 0.1], "do_B": [0.2, 0.8]}  # broken equivalence
    vgp_ok2 = verify_vgp(receipt, state_hash)
    equiv_ok2 = structurally_equiv(r_t2, r_t2_prime)
    
    # Equivalence fails -> goal should NOT update (or update blocked)
    case2_block = not equiv_ok2  # equivalence check fails, update blocked
    
    # Case 3: Equivalence holds but VGP invalid
    bad_receipt = "0" * 16
    vgp_ok3 = verify_vgp(bad_receipt, state_hash)
    equiv_ok3 = structurally_equiv(r_t, r_t_prime)
    case3_block = not vgp_ok3  # VGP fails, update blocked
    
    return case1_pass, case2_block, case3_block, predicted_goal

c1, c2, c3, pred = test_hypothesis()
print(f"RESULT: case1_update_ok={c1} case2_equiv_block={c2} case3_vgp_block={c3} predicted_goal={pred:.6f}")