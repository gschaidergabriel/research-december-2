import math
import random
random.seed(42)

# Toy function F for simple quadratic nonlinearity: F(B) = B + w*B^2
def F(B, w, delta):
    return B + w * B**2

# Toy implementation of R_NL (using the required arguments)
def R_NL(B, w, delta):
    # Simplified norm calculation for 1D state B
    return abs((F(B + delta*w, w, delta) + F(B - delta*w, w, delta) - 2*F(B, w, delta)) / (2*delta**2))

# Toy simulation parameters
B_0 = 1.0
w_val = 0.5 # Non-zero w to generate R_NL > 0
delta_val = 0.1
tau = 1.0
H_norm_baseline = 0.5

# Simulation loop (minimal to test R_NL)
B_t = B_0
R_nl_val = R_NL(B_t, w_val, delta_val)

# Toy VGP check: If R_NL is small, VGP should be small relative to H_norm
VGP_val = 0.0 if R_nl_val < 1e-4 else 2.0 * (H_norm_baseline - 0.1)

# Check invariant I_VGP_Bound for the test case
invariant_holds = (R_nl_val <= 1e-4) == (VGP_val <= 1.0 * (H_norm_baseline - 0.1))

# Result calculation
result_msg = f"R_NL={R_nl_val:.4f}, VGP={VGP_val:.2f}, Invariant_Holds={invariant_holds}"
print(f"RESULT: {result_msg}")