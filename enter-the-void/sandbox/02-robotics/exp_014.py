import random
import math

# Seed for determinism
random.seed(42)

# Parameters based on task (delta=0.1, 2*delta^2 = 0.02)
delta = 0.1
delta_sq_2 = 2 * delta**2
T_START = 50
T_MAX = 60

# Toy state B (single scalar for simplicity) and perturbation w
B = 1.0
w = 0.5

# Toy nonlinear mapping F(x) = x^2 (Quadratic, where R_NL isolates Q(w,w))
def F(x):
    return x * x

# Finite-difference residual calculation
def R_NL_calc(B, w, delta):
    F_plus = F(B + delta * w)
    F_minus = F(B - delta * w)
    F_B = F(B)
    # R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
    # For scalar, norm is abs value
    return abs((F_plus + F_minus - 2 * F_B) / delta_sq_2)

# Simulation loop (t > 50)
residual_values = []
for t in range(T_START, T_MAX + 1):
    # The state B/w does not evolve in this minimal check, only the residual is tested
    res = R_NL_calc(B, w, delta)
    residual_values.append(res)

# Check invariant I_PermutationBound
is_bounded = all(r < 1e-4 for r in residual_values)

# Result output
print(f"RESULT: Tested {len(residual_values)} steps. Max R_NL: {max(residual_values):.6e}, Bounded: {is_bounded}")