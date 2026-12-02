import random
import math

# Setup deterministic environment and parameters
random.seed(42)
tau = 0.5  # Catastrophic bound threshold
delta = 0.01
w = 0.1
R_t = [0.1, 0.2]
R_prime_t = [0.1, 0.2]
u_t = 1.0  # Non-zero controlled perturbation

# Simulate structural equivalence (simplification for toy model)
def is_structurally_equivalent(R, R_prime):
    return abs(R[0] - R_prime[0]) < 1e-6 and abs(R[1] - R_prime[1]) < 1e-6

# Simulate R_NL calculation for a (near) affine mapping
# R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
# For a system where F is close to affine, this should be small.
# We simulate a value slightly above the threshold to test the implication.
simulated_R_NL = 1.5e-4
def calculate_R_NL(R, w, delta):
    return simulated_R_NL

# Simulate rho_alpha constraint fulfillment (True for this test)
def check_rho_alpha(L_val):
    return True if L_val <= tau else False

# --- Test Execution ---
if is_structurally_equivalent(R_t, R_prime_t):
    rnl = calculate_R_NL(R_t, w, delta)
    rho_ok = check_rho_alpha(0.1) # Assume L=0.1 satisfies tau=0.5
    
    if rnl < 1e-4 and rho_ok:
        result_rnl = rnl
        result_rho = 1 # Satisfied
    else:
        result_rnl = rnl
        result_rho = 0 # Failed
else:
    result_rnl = float('inf')
    result_rho = 0

print(f"RESULT: R_NL={result_rnl:.6e}, rho_alpha_satisfied={result_rho}")