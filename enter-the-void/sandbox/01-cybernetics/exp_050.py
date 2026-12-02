import random
import math

# Setup deterministic environment and parameters
random.seed(42)
tau = 0.01  # Catastrophic bound threshold
delta = 0.1
B = 1.0    # Base state for calculation
w = 0.5    # Perturbation vector component

# Toy nonlinear function F(B) = B + w*B^2 (simplification of F(B)=AB+b+Q(w,w))
def F(b):
    return b + w * b * b

# Calculate R_NL using the finite-difference residual definition
def R_NL_calc(b, w_pert, d):
    f_b_plus = F(b + d * w_pert)
    f_b_minus = F(b - d * w_pert)
    two_f_b = 2 * F(b)
    numerator = f_b_plus + f_b_minus - two_f_b
    denominator = (2 * d) ** 2
    return abs(numerator / denominator)

# Simulate a single loop step (assuming R_t is stable enough for check)
r_nl_value = R_NL_calc(B, w, delta)

# Check the hypothesis: R_NL < tau
is_compensated = r_nl_value < tau

# Output the required result format
result_str = f"RESULT: Loop compensation threshold is defined by R_NL < tau, Measured R_NL={r_nl_value}"
print(result_str)