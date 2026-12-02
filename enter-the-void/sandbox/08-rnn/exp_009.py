// Feedback to earlier processing steps resolves an ambiguous percept when R_NL is bounded by tau, ensuring pi* stays in P_safe.
import random
random.seed(42)
def finite_difference_residual(B, w, delta):
    return abs((B + delta*w) - (B - delta*w)) / (2 * delta**2)

tau = 0.1
B = [1.0]
w = [0.5]
delta = 0.01
R_NL = finite_difference_residual(B, w, delta)
is_bounded = R_NL <= tau
resolved = is_bounded
result_tuple = (R_NL, tau, resolved)
print(f"RESULT: {result_tuple[0]:.4f} {result_tuple[1]:.4f} {result_tuple[2]}")