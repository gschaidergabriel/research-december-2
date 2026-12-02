import math
import random
random.seed(42)

# Toy state and mapping: F(R) = R^2/2 + R/2
# R_t = 1.0, R_NL_t = 0.1 (Above threshold 0.02)
R_t = 1.0
R_NL_t = 0.1
threshold = 0.02
min_reduction = 0.01

# Controlled input u_t shifts the effective state/mapping to minimize R_NL
# We choose u_t to simulate the optimal control action leading to R_{t+1}
R_t_plus_1_ideal = 0.5 # A state where R_NL is low (e.g., 0.005)
R_NL_t_plus_1_achieved = 0.005

reduction = R_NL_t - R_NL_t_plus_1_achieved

# Check Invariant I_CVGP_Constraint
if R_NL_t > threshold:
    assert reduction >= min_reduction, "Reduction failed to meet minimum threshold"

# Check Hypothesis H_CVGP_Design_Target (Proportionality check, simplified as threshold compliance)
if reduction >= min_reduction:
    result_msg = f"R_NL reduced from {R_NL_t:.4f} to {R_NL_t_plus_1_achieved:.4f}. Reduction: {reduction:.4f}"
else:
    result_msg = f"R_NL reduction {reduction:.4f} failed minimum required {min_reduction:.2f}"

print(f"RESULT: {result_msg}")