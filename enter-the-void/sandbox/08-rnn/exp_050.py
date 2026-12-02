import random
import math

random.seed(42)

def calculate_rnl(R_t, u_t, delta):
    # Toy implementation approximating the finite-difference residual R_NL
    # R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
    # Simplified: uses differences on a proxy function
    f_t = R_t * 0.5 + u_t * 0.1
    f_plus = (R_t + delta) * 0.5 + (u_t + delta) * 0.1
    f_minus = (R_t - delta) * 0.5 + (u_t - delta) * 0.1
    residual = abs(f_plus + f_minus - 2 * f_t) / (2 * delta**2)
    return residual

def calculate_h_norm(R_tp1):
    # Toy implementation for normalized entropy (0 to 1)
    # H_norm = H / log2(K). Assume K=4, log2(4)=2
    return abs(R_tp1 - 0.5) / 0.5

def check_feedback(R_t, u_t, R_tp1):
    rnl = calculate_rnl(R_t, u_t, 0.01)
    h_norm = calculate_h_norm(R_tp1)
    return rnl < 0.02 and h_norm <= 0.8

# Simulation Loop (t=1)
R_t = 0.45
u_t = 0.12
R_tp1 = 0.51

if check_feedback(R_t, u_t, R_tp1):
    resolved = True
else:
    resolved = False

result_value = 1.0 if resolved else 0.0
print(f"RESULT: {result_value} resolved")