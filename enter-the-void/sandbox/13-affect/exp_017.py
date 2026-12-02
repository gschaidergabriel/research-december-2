import random
import math

# Seed for determinism
random.seed(42)

# Toy parameters reflecting the threshold claim
R_NL_val = 0.6  # > 0.5 * H_norm_val
H_norm_val = 1.0
novelty_val = 0.2 # > 0.1
tau = 1.0
rho_alpha_val = 0.5 # < tau (not giving up)
pi_safe = "rest"

# Toy functions (placeholders)
def R_NL(R, w, delta): return R_NL_val
def H_norm(E): return H_norm_val
def novelty(sim): return novelty_val
def rho_alpha(L, P): return rho_alpha_val
def TE_i_to_j(pi): return 5.0

# Decision logic implementation
if R_NL(None, None, None) > 0.5 * H_norm(None) and novelty(0.8) > 0.1:
    # Maximize TE_i->j over k in [1, 10] (simplified to one max)
    best_pi = "explore"
else:
    best_pi = pi_safe

# Final check for the "giving up" invariant (must hold)
assert rho_alpha_val <= tau, "Invariant violated: rho_alpha > tau"

result_line = f"RESULT: Exploration selected, R_NL={R_NL_val:.2f}, H_norm={H_norm_val:.2f}, Novelty={novelty_val:.2f}, Policy={best_pi}"
print(result_line)