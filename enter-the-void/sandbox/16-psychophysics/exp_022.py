// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters for R_t, E_t, w, delta
R_t = [0.8] # Simulating H_norm(R_t) > 0.7 threshold
w = [0.1]
delta = 0.01
# Simulating R_NL <= 1e-4 condition
R_NL_val = 5e-5

# Mock Generative Mapping F and Successor State R_{t+1}
def F(R, E, u):
    # Simple linear/affine mock for deterministic result
    return [0.1 * R[0] + 0.1 * E[0] + 0.01 * u]

# Scenario check: H_norm > 0.7 AND R_NL <= 1e-4
condition_met = R_t[0] > 0.7 and R_NL_val <= 1e-4

if condition_met:
    # Simulate optimal input u_opt resulting in minimal error
    u_opt = 0.5
    R_t_plus_1 = F(R_t, [0.5], u_opt)
    # Invariant check: Error <= 1e-5
    error = abs(R_t_plus_1[0] - 0.1 * R_t[0] + 0.1 * 0.5 + 0.01 * 0.5) # Expected target based on u_opt
else:
    u_opt = 0
    R_t_plus_1 = F(R_t, [0.5], u_opt)
    error = abs(R_t_plus_1[0] - 0.1 * R_t[0] + 0.1 * 0.5 + 0.01 * 0)

# Final error magnitude check against invariant
invariant_holds = error <= 1e-5

RESULT: Condition met, Measured Error: {error:.2e}, Invariant Holds: {invariant_holds}