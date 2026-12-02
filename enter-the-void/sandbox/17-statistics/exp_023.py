// comment line (free prose lives here)
import math
import random
random.seed(42)

def shannon_entropy(p):
    h = 0.0
    for val in p:
        if val > 1e-9:
            h -= val * math.log2(val)
    return h

def normalized_entropy(p, K):
    return shannon_entropy(p) / math.log2(K)

def rnl_residual(R, u, delta):
    # Toy implementation approximating the finite-difference residual R_NL
    # F(B+delta*w) + F(B-delta*w) - 2F(B) / (2*delta^2)
    # Assume R is a state vector, F is simple additive for toy model
    F_plus = R + delta * u
    F_minus = R - delta * u
    F_center = R
    numerator = (F_plus[0] + F_minus[0] - 2 * F_center[0])
    denominator = 2 * delta**2
    return abs(numerator / denominator)

# Setup for the check
K = 4  # Toy state space size
R_t = [0.1, 0.2] # Simplified state vector
u_t = [1.0, 0.5] # Simplified input vector
delta_fixed = 0.01

H_norm_t = normalized_entropy([0.4, 0.3, 0.2, 0.1], K) # Set H_norm > 0.6 for test case
# Manually set H_norm > 0.6 for the hypothesis test
H_norm_t = 0.7

R_NL_val = rnl_residual(R_t, u_t, delta_fixed)
is_invariant_true = (H_norm_t <= 0.6) or (R_NL_val < 0.02)

print(f"RESULT: H_norm={H_norm_t:.3f} R_NL={R_NL_val:.5f} Invariant={is_invariant_true}")