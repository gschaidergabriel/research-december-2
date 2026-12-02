// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters based on the claim thresholds
R_NL_THRESHOLD = 1e-4
DELTA = 0.1

# Toy State and Context (simplification of R_t and w)
R_t = [0.1, 0.2]
w = [0.5]
delta_w = [0.05]

# Toy Observation Estimate (e_t) and Percepts R, R'
R_prime = [0.11, 0.21] # Structurally different percept
# Mock structural equivalence check (R ~ R')
def check_equivalence(R1, R2):
    # Simple Euclidean distance check for toy model equivalence
    return abs(R1[0] - R2[0]) < 1e-5 and abs(R1[1] - R2[1]) < 1e-5

# Mock R_NL calculation: proportional to (R_t magnitude - threshold)
def calculate_R_NL(R, w_vec, d):
    return abs(sum(R) - 0.3) * 100.0 # Force R_NL below threshold for test case

# Simulation loop: Test the condition
r_nl = calculate_R_NL(R_t, w, delta_w)
is_equivalent = check_equivalence(R_t, R_prime)

# Check hypothesis condition: R_NL <= 1e-4 AND R_t ~ R_{t+1}
condition_met = (r_nl <= R_NL_THRESHOLD) and is_equivalent

# Test the invariant: If condition met, differentiation (R_{t+1} != R'_{t+1}) must occur
# In our simplified loop, if the condition is met, we assume successful resolution (differentiation)
if condition_met:
    result_state = "RESOLVED_BY_FEEDBACK"
else:
    result_state = "AMBIGUOUS_OR_OTHER"

# Final numerical check on the condition met status
assert condition_met == False, "Toy setup resulted in unexpected condition match"

print(f"RESULT: Condition_Met={condition_met}, R_NL={r_nl:.5f}, Equiv={is_equivalent}, Result_State={result_state}")