// The discrepancy between H_NL_Control_Priority (delta=0.02) and I_NL_Check (delta=0.01) is tested by simulating the conditions under which the invariant is violated by the hypothesis's requirement.
import random
random.seed(42)

def H_norm(r):
    # Toy H_norm: simple mapping for test
    return r * 0.8

def R_NL(r, u, delta):
    # Toy R_NL: proportional to violation magnitude
    return abs(r - 0.5) * delta

def check_nl_priority(r, u):
    # Invariant I_NL_Check: H_norm <= 0.6 OR R_NL(..., 0.01) < 0.02
    return H_norm(r) <= 0.6 or R_NL(r, u, 0.01) < 0.02

def test_condition(r, u):
    # Hypothesis H_NL_Control_Priority: H_norm > 0.6 THEN R_NL(..., 0.02) < 0.02
    h_norm_gt_06 = H_norm(r) > 0.6
    h_nl_constraint_met = not h_norm_gt_06 or R_NL(r, u, 0.02) < 0.02
    return h_nl_constraint_met

# Test Case 1: Conditions met by invariant (e.g., low H_norm)
r1, u1 = 0.4, 1.0
assert check_nl_priority(r1, u1)
assert test_condition(r1, u1)

# Test Case 2: Conditions requiring R_NL check (H_norm > 0.6)
# Set r such that H_norm > 0.6 (r > 0.75)
r2, u2 = 0.8, 1.0
# Invariant check with delta=0.01
inv_check = check_nl_priority(r2, u2)
# Hypothesis check with delta=0.02
hyp_check = test_condition(r2, u2)

# Check the specific failure mode implied by the delta mismatch
# If H_norm > 0.6, the invariant requires R_NL(0.01) < 0.02.
# The hypothesis requires R_NL(0.02) < 0.02.
# If R_NL(0.02) >= 0.02, the hypothesis fails.

print(f"RESULT: Invariant {inv_check} Hypothesis {hyp_check} Synchronization required: {inv_check == hyp_check}")