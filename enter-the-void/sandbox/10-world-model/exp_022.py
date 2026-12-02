// comment line Toy simulation checking R_NL constraint under controlled equivalence (R ≅ R') and bounded risk (rho_alpha <= tau). We simplify R_NL using the finite-difference residual form R_NL(B,w,δ) for a simple quadratic map.
import random
random.seed(42)

# Define parameters based on constraints
tau = 0.1
delta = 0.01
w = 0.5

# Toy state B (single scalar for simplicity)
B = 1.0

# Toy non-linear function F(x) = x^2 + 0.1*x
def F(x):
    return x * x + 0.1 * x

# Finite-difference residual approximation R_NL(B,w,δ)
def calculate_R_NL(B, w, delta):
    return abs((F(B + delta*w) + F(B - delta*w) - 2 * F(B)) / (2 * delta**2))

# Check conditions: R ≅ R' implies R_NL < 1e-4 AND rho_alpha <= tau
r_nl = calculate_R_NL(B, w, delta)
risk_bounded = 0.05 <= tau # Assuming rho_alpha is held at 0.05 for the test case

if r_nl < 1e-4 and risk_bounded:
    result_val = r_nl
else:
    result_val = r_nl * 100 # Failure indicator

print(f"RESULT: {result_val} {risk_bounded}")