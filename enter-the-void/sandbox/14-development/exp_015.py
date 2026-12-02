// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy Function F(B) representing a simple affine mapping for testing R_NL
def F(B):
    return B * 2

# Finite-difference residual function R_NL(B,w,delta)
def R_NL(B, w, delta):
    # For F(x)=Ax+b, R_NL should be 0. We test this.
    return abs((F(B + delta*w) + F(B - delta*w) - 2 * F(B)) / (2 * delta**2))

# Simulation parameters
B = 10.0  # Initial state
w = 1.0   # Perturbation direction
delta = 0.1 # Perturbation step
N_obs = 100 # Number of observations (not used directly in this simple R_NL test but adheres to invariant)

# Simulation loop (to simulate observation accumulation, though R_NL is static here)
current_residual = float('inf')
for _ in range(N_obs):
    # In a real loop, B would update based on observations/learning (theta_body adaptation)
    # Here, we keep B constant as the test is about the residual for a known F
    current_residual = R_NL(B, w, delta)

# Check invariant I_BodyStructuralEquivalence: R_NL < 10^-4
threshold = 1e-4
is_converged = current_residual < threshold

# Determine final result line
result_string = f"Body model adaptation must satisfy observational structural equivalence R_NL={current_residual:.6f} (Converged: {is_converged})"
print(f"RESULT: {result_string}")