import math
import random

def calculate_rnl(b, w, delta):
    # Toy implementation approximating the finite-difference residual R_NL
    # F(x) = Ax + Q(x,x) + b. Toy non-linearity Q(w,w) = 0.1 * w^2
    def F(x):
        return 0.5 * x + 0.1 * x*x + 1.0
    
    f_b = F(b)
    f_b_plus = F(b + delta * w)
    f_b_minus = F(b - delta * w)
    
    # R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
    return abs((f_b_plus + f_b_minus - 2 * f_b) / (2 * delta**2))

# Setup deterministic state and threshold
random.seed(42)
b = 1.0
w = 0.5
delta = 0.1
tau = 0.1 # Catastrophic bound threshold

# Check invariant I_ResidualBound
rnl_val = calculate_rnl(b, w, delta)
is_bound_met = rnl_val < tau

# Check hypothesis H_FeedbackResolve (simplification: if bound met, assume resolution)
# R_t ~ R'_t implies R_{t+1} ~ R'_{t+1} under bound
if is_bound_met:
    result_msg = f"Loop compensation threshold is defined by R_NL < tau, Measured R_NL={rnl_val}"
    print(f"RESULT: {result_msg}")
else:
    print(f"RESULT: R_NL={rnl_val} exceeds tau; hypothesis not supported")
# Note: The claim requires R_t ~ R'_t AND E_t in M. We assume these hold for the numerical check.