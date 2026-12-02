// comment line (free prose lives here)
import math
import random
random.seed(42)

# Define parameters based on framework (Toy values)
tau = 10.0
delta = 0.1
h_norm_test = 0.7  # > 0.6
threshold_rnl = tau / (h_norm_test * 10)

# Toy states and inputs
B = [1.0, 2.0] # State B
w = [0.1, -0.1] # Perturbation w
# Assume R_t \cong R'_t holds (structural equivalence)

# Toy Generative Mapping F(B) = B + w (Linear for simple R_NL calc, but we check the formula)
def F(x):
    return [x[0] + w[0], x[1] + w[1]]

# Finite-difference residual calculation R_NL(B,w,δ)
def RNL(B, w, delta):
    F_plus = F([B[0] + delta*w[0], B[1] + delta*w[1]])
    F_minus = F([B[0] - delta*w[0], B[1] - delta*w[1]])
    F_B = F(B)
    
    diff_x = (F_plus[0] + F_minus[0] - 2*F_B[0]) / (2*delta**2)
    diff_y = (F_plus[1] + F_minus[1] - 2*F_B[1]) / (2*delta**2)
    
    # L2 norm
    return math.sqrt(diff_x**2 + diff_y**2)

# Execute check
rnl_val = RNL(B, w, delta)
check_result = (rnl_val < threshold_rnl)

# Print result as specified (using RNL, not RNB)
print(f"RESULT: {check_result} {h_norm_test} {rnl_val}")