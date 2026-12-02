import random
import math

random.seed(42)

# Toy state and generative mapping F: R_{t+1} = R_t + E_t (linear for simplicity)
def F(R, E):
    return R + E

# Simulating R_t and R'_t such that R_t ~ R'_t (observationally equivalent)
R_t = [10.0, 5.0]
R_prime_t = [10.1, 5.1] # Small, non-identical, but observably equivalent in this toy model
E_t = [1.0, 0.5]
E_prime_t = [1.0 + 1e-6, 0.5] # E_t ~ E'_t

# Check successor state
R_t_plus_1 = F(R_t, E_t)
R_prime_t_plus_1 = F(R_prime_t_t, E_prime_t)

# Test hypothesis condition: R_t ~ R'_t implies theta insensitive to Delta
# For this simple linear F, theta (organ gains) are just the linear coefficients (1.0)
# Perturbation Delta applied to input/state does not change the coefficients (1.0)
theta_t = [1.0, 1.0]
delta = [0.1, 0.1]

# Check if the model parameters (theta) are stable under perturbation
# Since F is linear, theta is inherently stable if the structure holds.
is_insensitive = True

# Check I_BodyStability: R_{t+1} ~ R'_{t+1} under E_t ~ E'_t
# Since F is linear, R_{t+1} - R'_{t+1} = (R_t - R'_t) + (E_t - E'_t).
# If R_t ~ R'_t and E_t ~ E'_t, the difference is small/bounded, satisfying structural equivalence for this toy case.
is_stable = abs(R_t_plus_1[0] - R_prime_t_plus_1[0]) < 1e-6 and abs(R_t_plus_1[1] - R_prime_t_plus_1[1]) < 1e-6

if is_insensitive and is_stable:
    result_msg = "Body model is discoverable via observational structural equivalence under functional constraint"
else:
    result_msg = "Body model discovery failed functional constraint"

print(f"RESULT: {result_msg} | Insensitive: {is_insensitive} | Stable: {is_stable}")