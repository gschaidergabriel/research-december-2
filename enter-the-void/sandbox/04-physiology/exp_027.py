import random
random.seed(42)

# Toy parameters for R_NL check
B = 1.0
w = 0.5
delta = 0.1
# Toy nonlinear function F(B+delta*w) = (B+delta*w)^2 (simple non-linear case)
def F(x):
    return x * x

# Simulate R_NL calculation: ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
B_plus = B + delta * w
B_minus = B - delta * w
numerator = F(B_plus) + F(B_minus) - 2 * F(B)
denominator = 2 * delta**2
R_NL_value = abs(numerator / denominator)

# Mock structural equivalence check (always true for this test case)
is_equivalent = True

# Check hypothesis condition: (R_t ≅ R'_t AND E_t is unobserved) IMPLIES R_NL < 1e-3
check_pass = (is_equivalent and R_NL_value < 1e-3) or (not is_equivalent)

RESULT: R_NL_value={:.8f} Check_Pass={}
print(f"RESULT: R_NL_value={R_NL_value:.8f} Check_Pass={check_pass}")