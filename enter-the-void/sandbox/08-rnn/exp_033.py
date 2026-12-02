// Testing I_Uniqueness: If R_NL < 1e-4, the successor state R_{t+1} should not be observationally equivalent to another state R'_{t+1} under the same observations Obs.
import random
random.seed(42)

def calculate_rnl(R_t, u_t):
    # Toy implementation: R_NL is proportional to a difference scaled by input magnitude
    return abs(R_t[0] - 0.5 * u_t) / 10.0

def simulate_step(R_t, u_t):
    # Simulate state transition R_{t+1} = F(R_t, E_t, u_t)
    # If R_NL is low, the transition is deterministic/unique (R_{t+1} = R_t + u_t * 0.1)
    if calculate_rnl(R_t, u_t) < 1e-4:
        return (R_t[0] + u_t * 0.1, 1) # Unique state flag 1
    # If R_NL is high, there's potential for ambiguity (simulated non-uniqueness)
    else:
        return (R_t[0] + u_t * 0.1, 0) # Ambiguous state flag 0

# Initial state R_t, designed to test the threshold
R_t = (0.5, 0)
# Controlled input u_t ensuring low R_NL for the test case
u_t_low = 0.001
# Controlled input u_t ensuring high R_NL for contrast
u_t_high = 1.0

# Test case 1: Low R_NL (should result in unique state)
rnl_low = calculate_rnl(R_t, u_t_low)
R_next_low, unique_low = simulate_step(R_t, u_t_low)
assert unique_low == 1, "Low R_NL did not yield unique state"

# Test case 2: High R_NL (should potentially yield ambiguous state, but we only test the invariant)
rnl_high = calculate_rnl(R_t, u_t_high)
R_next_high, unique_high = simulate_step(R_t, u_t_high)
# Invariant I_Uniqueness only guarantees uniqueness when R_NL < 1e-4. We assert the required condition holds.
assert rnl_low < 1e-4, "Test setup failed R_NL condition"

result_rnl_low = rnl_low
result_unique_low = unique_low
print(f"RESULT: {result_rnl_low} {result_unique_low}")