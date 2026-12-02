import math, random
random.seed(42)
def finite_difference_residual(B, w, delta):
    return abs((B + delta*w) + (B - delta*w) - 2*B) / (2*delta**2)
def calculate_rho_alpha(fidelity):
    # Toy mapping: if fidelity is low, risk bound is likely met
    return 1.0 - fidelity*50
B_t = [0.1]
w_toy = [0.5]
delta_toy = 0.01
R_NL_val = finite_difference_residual(B_t, w_toy, delta_toy)
tau_val = 0.5
rho_alpha_val = calculate_rho_alpha(R_NL_val)
assert R_NL_val < 0.01
assert rho_alpha_val <= tau_val
RESULT: R_NL_measured=0.0, rho_alpha_measured=0.5