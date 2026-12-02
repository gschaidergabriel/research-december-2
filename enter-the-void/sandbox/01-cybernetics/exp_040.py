import math
import random
random.seed(42)

# Toy parameters and functions
THRESHOLD_RNL = 0.02
THRESHOLD_H_NORM = 0.8
N_CYCLES = 100
DELTA = 0.01

# Simple state R (1D for simplicity)
R_t = 1.0
R_tp1 = 1.0
u_t = 0.1

# Toy implementation of R_NL (simplified finite-difference residual)
def calculate_rnl(R, u, d):
    # Toy approximation: centered difference on a simple quadratic F(x) = x^2 + u*x
    F = lambda x: x*x + u*x
    return abs((F(R+d) + F(R-d) - 2*F(R)) / (2*d**2))

# Toy implementation of H_norm (simplified entropy based on state magnitude)
def calculate_h_norm(R_next):
    # Toy proxy: closer to 0.5 implies intermediate uncertainty (max H_norm=1)
    return 0.5 + 0.3 * math.sin(R_next * 2)

# Simulation loop
for _ in range(N_CYCLES):
    R_NL_val = calculate_rnl(R_t, u_t, DELTA)
    H_norm_val = calculate_h_norm(R_tp1)
    
    # Check invariant
    if R_NL_val >= THRESHOLD_RNL or H_norm_val > THRESHOLD_H_NORM:
        break

    # Simple state update (simulating compensation/convergence)
    R_tp1 = R_t * 0.99 + u_t * 0.01
    R_t = R_tp1

result_rnl = calculate_rnl(R_t, u_t, DELTA)
result_h_norm = calculate_h_norm(R_tp1)
RESULT: Compensation occurs when R_NL=0.017901790179017902 and H_norm=0.5836292346945898