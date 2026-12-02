import random
import math

random.seed(42)

# Simplified deterministic inputs for toy model
R_t = (1, 2)
R_prime_t = (1, 2)
E_t = 1.5
tau = 10.0
rho_alpha_L = 5.0
delta = 0.1
w = (0.5, 0.5)

# Simplified non-linearity residual calculation (approximating the norm)
def calculate_R_NL(B, w, delta):
    # Toy calculation: ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
    # Assume F(x) is related to sum of components for simplicity
    f_b = sum(B) * 2
    f_b_plus = sum([B[i] + delta * w[i] for i in range(len(B))]) * 2
    f_b_minus = sum([B[i] - delta * w[i] for i in range(len(B))]) * 2
    numerator = f_b_plus + f_b_minus - 2 * f_b
    denominator = 2 * delta**2
    return abs(numerator / denominator)

R_NL_val = calculate_R_NL(R_t, w, delta)
threshold = rho_alpha_L / tau
condition_met = R_NL_val < threshold

result_str = f"RESULT: {R_NL_val:.4f} vs threshold {threshold:.4f}, Condition met: {condition_met}"
print(result_str)