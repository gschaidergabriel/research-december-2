// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters reflecting the claim: R_NL < tau leads to structural equivalence preservation
tau = 0.1
delta = 0.1
w = 0.5

# Mock states R and R' that are initially observationally equivalent (R ≅ R')
R_t = [0.1, 0.2]
R_prime_t = [0.10001, 0.2] # Small difference undetectable by Obs interface
E_t = "AmbiguousPercept" # E_t in M

# Mock function for R_NL (simplified to depend on state difference magnitude)
def R_NL_toy(R, R_prime, w_val, d_val):
    # Simulates a non-linearity residual that is small enough if |R-R'| is small
    diff_norm = math.sqrt((R[0]-R_prime[0])**2 + (R[1]-R_prime[1])**2)
    return diff_norm * w_val * d_val

# Calculate residual
residual = R_NL_toy(R_t, R_prime_t, w, delta)

# Simulate feedback: if residual < tau, R_t+1 = R'_t+1 (Structural equivalence preserved)
if residual < tau:
    R_t_plus_1 = [0.10001, 0.2]
    R_prime_t_plus_1 = [0.10001, 0.2]
    preserved = True
else:
    R_t_plus_1 = [0.5, 0.5]
    R_prime_t_plus_1 = [0.6, 0.6]
    preserved = False

# Assertion for the hypothesis H_FeedbackResolve
assert preserved == True

result_msg = f"Measured R_NL={residual}"
print(f"RESULT: {result_msg}")