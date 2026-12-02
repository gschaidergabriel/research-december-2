// comment line (free prose lives here)
import math
import random
random.seed(42)
def calculate_rnl(R_t, R_w_plus, R_w_minus, delta):
    return abs((R_w_plus + R_w_minus - 2 * R_t) / (2 * delta**2))

R_t = [1.0, 2.0]
w = [0.1, -0.1]
delta = 0.01
# Toy nonlinear function: R_t+1 = R_t + w*w_interaction + noise
# Simulating R_t+1 for perturbed states (non-affine)
R_w_plus = [1.105, 2.095]
R_w_minus = [0.995, 1.905]

rnl = calculate_rnl(R_t, R_w_plus, R_w_minus, delta)
epsilon_nl = 0.05
is_nonlinear = rnl > epsilon_nl
RESULT: R_NL_measured=%.4f Nonlinearity_Confirmed=%s
print(f"RESULT: R_NL_measured={rnl:.4f} Nonlinearity_Confirmed={is_nonlinear}")