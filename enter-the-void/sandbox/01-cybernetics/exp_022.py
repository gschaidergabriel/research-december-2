import math
import random

random.seed(42)

# Parameters based on framework definitions
tau = 0.1  # Catastrophic bound threshold
delta = 0.01
# Toy system parameters
B = 1.0  # State B
w = 0.5  # Perturbation vector w
# Toy generative mapping F(x) = Ax + Q(x,x) + b. For simplicity, use a known non-linear form: F(x) = x^2
def F(x):
    return x * x

# Calculate R_NL: ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
B_plus = B + delta * w
B_minus = B - delta * w
R_NL_val = (F(B_plus) + F(B_minus) - 2 * F(B)) / (2 * delta**2)

# Check hypothesis condition
is_stable = R_NL_val < tau

# Simulate a single step of the loop assuming the invariant holds when stable
if is_stable:
    R_next = F(B) # Simple state update when controlled
else:
    R_next = B + 0.1 # Forced deviation if unstable

print(f"RESULT: R_NL={R_NL_val:.5f}, Stable={is_stable}, R_next={R_next:.5f}")