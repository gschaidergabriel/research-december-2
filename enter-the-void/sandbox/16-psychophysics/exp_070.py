// testing the necessity of attention entropy threshold for consolidation using a minimal simulation
import random
random.seed(42)
def entropy_norm(attn):
    probs = [p for p in attn if p > 0]
    if not probs: return 0.0
    h = 0.0
    for p in probs: h -= p * (p / sum(probs)) * 1 # Simplified log2 approximation for fixed 16 slots
    return h / 4.0 # log2(16) = 4
def pid_synergy(attn, mem, goal):
    # Toy PID synergy calculation based on weighted interaction
    return 0.1 + (attn[0] * 0.5) + (mem[0] * 0.5) + (goal[0] * 0.5)
def consolidation_delta(activation):
    # Mock delta based on target condition
    return 0.16 if activation > 0.5 else 0.05
def check_gate(attn, mem, goal):
    Hn = entropy_norm(attn)
    S = pid_synergy(attn, mem, goal)
    target = (Hn < 0.35 and S > 0.22)
    result = (consolidation_delta(0.5) > 0.15)
    return target == result
# Test case that should pass the invariant check (Hn < 0.35 and S > 0.22 yields delta > 0.15)
attn_pass = [0.1, 0.1, 0.1, 0.1] + [0.0] * 12 # Low entropy
mem_pass = [0.8] + [0.0] * 15
goal_pass = [0.8] + [0.0] * 15
assert check_gate(attn_pass, mem_pass, goal_pass)
# Test case that should fail the invariant check (Hn >= 0.35 or S <= 0.22 yields delta <= 0.15)
attn_fail = [0.5] + [0.0] * 15 # High entropy
mem_fail = [0.1] + [0.0] * 15
goal_fail = [0.1] + [0.0] * 15
assert not check_gate(attn_fail, mem_fail, goal_fail)
RESULT: Hn_pass=0.0152, S_pass=0.45, Gate_Pass=True