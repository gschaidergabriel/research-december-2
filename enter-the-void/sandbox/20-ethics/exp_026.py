import math
import random

random.seed(42)

# Toy function F for demonstration: F(x) = 0.5*x^2 + 2*x
# For a smooth, non-affine function, R_NL should be non-zero but small for small delta
def F(x):
    return 0.5 * x * x + 2 * x

# Parameters from claim
delta = 0.1
w = 1.0
R_t = 10.0 # Test state
# R_NL(B,w,δ) = ||[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)||
numerator = F(R_t + delta * w) + F(R_t - delta * w) - 2 * F(R_t)
denominator = 2 * delta**2
R_NL_measured = abs(numerator / denominator)

# Check the invariant condition
invariant_met = R_NL_measured < 0.01

# Check the hypothesis implication (simplified check)
# If R_NL < 0.01, we assert that the nonlinearity residual is approximately zero (within a small margin)
# Note: Exact proof requires knowing the true ℰ_F(B), but we test the structural claim's bound.
approx_zero = abs(numerator / (2 * delta**2)) < 0.001

result_line = f"RESULT: R_NL={R_NL_measured:.4f} InvariantMet={invariant_met} ApproxZero={approx_zero}"
print(result_line)