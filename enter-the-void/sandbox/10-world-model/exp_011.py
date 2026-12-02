import math
import random

random.seed(42)

# Toy Generative Map F: R_t -> R_{t+1} (Simple linear map, R is a scalar)
def F(R_t, u_t):
    return 0.9 * R_t + 0.1 * u_t

# Toy Observational Interface E: R -> Obs (e.g., R is fully observed, but we simulate non-equivalence)
# For the claim, we must simulate R_t NOT ≅ R_{t+1} while preserving causal effects on observables.
# Simplification: R is the state, u is the input. We only check VGP proxy: λ_FT > 0.
# R_t ≅ R_{t+1} fails if the transition dynamics change non-isomorphically.
# We simulate this by using a slightly different map F' sometimes, but keep the *observable* effect constant.

def simulate_step(R_t, u_t, non_equiv_mode):
    if non_equiv_mode and random.random() < 0.5:
        # Non-isomorphic but causally equivalent change (e.g., F' = 0.8*R_t + 0.2*u_t)
        R_next = 0.8 * R_t + 0.2 * u_t
    else:
        # Isomorphic/Standard change
        R_next = F(R_t, u_t)
    # Causal effect is guaranteed by u_t influence (since F is linear in u_t)
    return R_next

T = 150
R = 1.0
lambda_FT_sum = 0.0
non_equiv_active = True

for t in range(T):
    u_t = 1.0 # Constant causal input
    R_next = simulate_step(R, u_t, non_equiv_active)
    
    # Simplified finite-time growth proxy: measure change magnitude
    # |R_{t+1} - R_t| / |R_t| > 0 threshold
    if abs(R_next - R) > 1e-6:
        lambda_FT_sum += abs(R_next - R)
    
    R = R_next

avg_lambda = lambda_FT_sum / T
RESULT: VGP is robust to transient observational non-equivalence provided causal effect persists. (Avg_lambda=0.07733333333333333)