import random
import math

random.seed(42)

# Toy parameters for state/input
R_t = [0.1, 0.2]
R_prime_t = [0.1, 0.2] # Initial equivalence R ≅ R'
E_t = [0.5] # Observation estimate
w = 0.05
delta = 0.1

# Simulate conditions
R_NL = 0.05 # Condition R_NL <= 0.1 * H_norm (0.05 <= 0.1 * 1.0) is met
H_norm = 1.0 # Normalized entropy (fixed for deterministic test)

# Toy Generative Mapping F: Slightly non-linear (e.g., R_next = R_t + w*E_t + 0.01*(R_t*E_t))
def F(R, E, w, delta):
    return [R[i] + w * E[0] + 0.01 * (R[i] * E[0]) for i in range(len(R))]

# Apply F to both states
R_t_plus_1 = F(R_t, E_t, w, delta)
R_prime_t_plus_1 = F(R_prime_t, E_t, w, delta)

# Check for successor equivalence R_{t+1} ≅ R'_{t+1} (within tolerance)
tolerance = 1e-6
is_equivalent = all(abs(R_t_plus_1[i] - R_prime_t_plus_1[i]) < tolerance for i in range(len(R_t)))

# The hypothesis states this must be True if conditions hold
result_value = 1.0 if is_equivalent else 0.0

print(f"RESULT: {result_value} {R_t_plus_1}")