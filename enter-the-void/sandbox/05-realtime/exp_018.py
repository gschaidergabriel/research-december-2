import math
import random

random.seed(42)

# Define parameters based on framework (Toy values)
tau = 0.5  # Catastrophic bound threshold
delta = 0.1
w = 0.5    # Perturbation vector component
B = 1.0    # Base state value
# Toy non-linear function F(x) = x^2 (for testing R_NL)
def F(x):
    return x * x

# Calculate R_NL: ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
B_plus = B + delta * w
B_minus = B - delta * w
numerator = F(B_plus) + F(B_minus) - 2 * F(B)
denominator = 2 * delta**2
R_NL = abs(numerator / denominator)

# Check hypothesis condition: R_NL < tau
is_bounded = R_NL < tau

# Check invariant implication (simplification for toy test: if bounded, assume equivalence holds for this step)
# Since R_NL is calculated deterministically, we check the inequality directly.

result_str = f"RESULT: R_NL={R_NL:.4f}, tau={tau}, Bounded={is_bounded}"
print(result_str)