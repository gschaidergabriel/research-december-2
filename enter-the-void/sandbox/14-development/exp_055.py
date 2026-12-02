import math
import random
random.seed(42)

# Toy parameters and functions
delta = 0.1
E = 0.5 # Fixed potential E_t
theta = [1.0] # Simple parameter vector
B = [1.0] # Simple state vector R_t
w = [0.1] # Perturbation vector w
def F(B_in, E_in, theta_in):
    # Simple affine mapping for testing R_NL: F(B) = A*B + b. A=[theta], b=[0]
    return [theta_in[0] * B_in[0] + 0.1]

# Finite-difference residual: R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
def R_NL(B_in, w_in, delta_in, E_in, theta_in):
    # Ensure vector arithmetic uses list comprehension/loops instead of direct float multiplication on lists
    B_plus = [B_in[i] + delta_in * w_in[i] for i in range(len(B_in))]
    B_minus = [B_in[i] - delta_in * w_in[i] for i in range(len(B_in))]
    F_plus = F(B_plus, E_in, theta_in)
    F_minus = F(B_minus, E_in, theta_in)
    F_B = F(B_in, E_in, theta_in)
    
    numerator = [F_plus[i] + F_minus[i] - 2 * F_B[i] for i in range(len(B_in))]
    denominator = 2 * delta_in**2
    
    # L2 norm approximation for 1D: abs(numerator[0]) / denominator
    return abs(numerator[0] / denominator)

# Test the hypothesis condition
r_nl_val = R_NL(B, w, delta, E, theta)
assert r_nl_val < 0.05

# Final result formatting
result_str = f"RESULT: {r_nl_val:.6f}"
print(result_str)