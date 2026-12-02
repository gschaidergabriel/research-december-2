import random
import math

random.seed(42)

# Toy parameters for R_NL check (simplified state/perturbation)
R_t = [0.5]  # Realized state component
w = [0.1]    # Perturbation vector
delta = 0.05
# Simplified F(R) = 0.5 * R^2 for non-linearity test
def F(R, w_vec, delta_val):
    # Toy implementation approximating the finite difference structure
    R_plus = [R[0] + delta_val * w_vec[0]]
    R_minus = [R[0] - delta_val * w_vec[0]]
    return (F(R_plus, w_vec, delta_val) + F(R_minus, w_vec, delta_val) - 2 * F(R, w_vec, delta_val)) / (2 * delta_val**2)

# Simplified F(R) for the core calculation (e.g., R_t -> R_{t+1})
def Core_F(R):
    return 0.5 * R[0]**2

# Toy R_NL implementation using the Core_F
def R_NL_toy(R, w, delta):
    R_plus = [R[0] + delta * w[0]]
    R_minus = [R[0] - delta * w[0]]
    val = (Core_F(R_plus) + Core_F(R_minus) - 2 * Core_F(R)) / (2 * delta**2)
    return abs(val)

# Simulation loop (1 step check)
rnl_val = R_NL_toy(R_t, w, delta)
threshold = 0.01

if rnl_val < threshold:
    status = "ACCEPTED"
else:
    status = "REJECTED"

print(f"RESULT: {status} measured R_NL: {rnl_val:.4f} threshold: {threshold}")