import math
import random

random.seed(42)

# Toy state and observation mapping for kinematic discovery
R_t = [0.1, 0.2]
u_kin = [1.0, 0.0]
# Simple F: linear transition + input effect
def F(R, E, u):
    return [R[0] + u[0]*0.5, R[1] + u[1]*0.1]

# Simple observation mapping: first component changes with R[0]
def Obs(R):
    return R[0]

R_t_plus_delta = F(R_t, [0.0], u_kin)
e_t = Obs(R_t)
e_t_plus_delta = Obs(R_t_plus_delta)

# Check invariant I_Somatic_Equivalence (simplified for this check)
# If u_kin != 0, then e(t) != e(t+delta)
is_distinct = e_t != e_t_plus_delta

# Check observational structural equivalence (simplified: identical observable output)
# For the claim to hold (R ~ R'), we need the change to be *detectable* via Obs.
# The invariant requires the change in state to be reflected in observation if action was taken.
# We assert the change is observable given non-zero input.
assert is_distinct == True

# Final verification of the claim's core idea: Action leads to observable state change
result_metric = e_t_plus_delta - e_t

print(f"RESULT: {result_metric[0]:.4f} {result_metric[1]:.4f}")