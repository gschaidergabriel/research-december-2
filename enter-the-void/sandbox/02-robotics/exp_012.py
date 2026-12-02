import random
import math
random.seed(42)

# Define simple linear F(B) = A*B + b. A=2, b=1.
def F(B):
    return 2 * B + 1

# Finite-difference residual function R_NL
def R_NL(B, w, delta):
    F_plus = F(B + delta * w)
    F_minus = F(B - delta * w)
    numerator = F_plus + F_minus - 2 * F(B)
    denominator = 2 * delta**2
    return abs(numerator / denominator)

# Simulation parameters
B_init = 0.0
w_val = 0.5
delta_val = 0.1
cycles = 5
threshold = 1e-4

B_t = B_init
print(f"RESULT: Final R_NL at t={cycles}: {R_NL(B_t, w_val, delta_val)}")