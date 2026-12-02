import math
import random

def F(B, w, delta):
    # Toy non-linear F: F(B) = B + w*B^2
    return B + w * B * B

def R_NL(B, w, delta):
    # Simulating the norm calculation for a scalar-like state B
    f_plus = F(B + delta*w, w, delta)
    f_minus = F(B - delta*w, w, delta)
    f_base = F(B, w, delta)
    return abs((f_plus + f_minus - 2 * f_base) / (2 * delta**2))

# Fixed parameters for deterministic test
B_t = 1.0
w_val = 0.5
delta = 0.01
tau = 1.0
rho_alpha = 0.5 # < tau
attention_selected = True

# Check function implementation
def check_selection(rho_alpha, tau, R_NL_val):
    if rho_alpha >= tau:
        return True
    return R_NL_val > 1e-4

# Simulation
nl_val = R_NL(B_t, w_val, delta)
result = check_selection(rho_alpha, tau, nl_val)

print(f"RESULT: {result} {nl_val:.5f}")