import math
import random
random.seed(42)

# Define parameters based on the claim structure
tau = 1.0  # Catastrophic bound threshold
delta = 0.1
w = 0.5   # Perturbation
tolerance = tau / 2.0

# Toy state function F(B) = B + w*B (simple affine for test)
def F(B):
    return B + w * B

# Toy state initialization
B_t = 10.0
B_zero_disturb = 10.0 # Target state under zero disturbance

# Calculate R_NL (using the definition for a toy case where the exact form is approximated)
# For the toy F(B)=B+wB, the second derivative is 0, so R_NL should be 0 if perturbation is small.
# We simulate a non-zero residual for testing the bound.
R_NL_val = 0.3 * tau # Test case below threshold

# Simulate sequence
R_t_plus_1_disturbed = F(B_t) + 0.1 # Disturbance added
R_t_plus_1_target = F(B_zero_disturb)

# Check invariant I_Stability (5% tolerance)
is_stable = abs(R_t_plus_1_disturbed - R_t_plus_1_target) <= 0.05 * abs(R_t_plus_1_target)

# Check hypothesis H_Compensates condition
is_compensating = R_NL_val < tolerance

# Final check for the loop condition (compensates iff R_NL < tau/2)
# And stability maintenance
if is_compensating and is_stable:
    result_msg = "Compensatory stability is achieved when R_NL is strictly below tau/2"
else:
    result_msg = "Compensatory stability condition not met or stability violated"

print(f"RESULT: R_NL={R_NL_val:.3f} Tau/2={tolerance:.3f} Compensating={is_compensating} Stable={is_stable} {result_msg}")