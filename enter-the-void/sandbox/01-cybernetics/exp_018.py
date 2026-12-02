import math
import random

random.seed(42)

# Toy parameters reflecting the claim thresholds
R_NL_THRESHOLD = 1e-4
RHO_ALPHA_TAU = 0.5 # Assume tau is 0.5 for testing
W_DELTA = 0.1
DELTA = 0.01

# Simulate states R and R' that are observationally equivalent (R ≅ R')
# Since we cannot implement R≅R' fully, we assume the state allows for the test
def finite_difference_residual(B, w, delta):
    # Toy non-linear function F(x) = x^2 + 0.1*w
    def F(x):
        return x*x + 0.1*w
    
    val1 = F(B + delta*w)
    val2 = F(B - delta*w)
    val_B = F(B)
    
    # R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
    return abs((val1 + val2 - 2*val_B) / (2 * delta**2))

# Test Case 1: R_NL > Threshold (Compensation expected)
B_good = 10.0
rnl_good = finite_difference_residual(B_good, W_DELTA, DELTA)
rho_alpha_good = 0.3 # Within constraint
compensates = rnl_good > R_NL_THRESHOLD and rho_alpha_good <= RHO_ALPHA_TAU

# Test Case 2: R_NL <= Threshold (Oscillation expected)
B_bad = 0.1
rnl_bad = finite_difference_residual(B_bad, W_DELTA, DELTA)
rho_alpha_bad = 0.1 # Within constraint
oscillates = rnl_bad <= R_NL_THRESHOLD and rho_alpha_bad <= RHO_ALPHA_TAU

result_string = f"R_NL_Good={rnl_good:.6f}, Compensates={compensates}, R_NL_Bad={rnl_bad:.6f}, Oscillates={oscillates}"
print(f"RESULT: {result_string}")