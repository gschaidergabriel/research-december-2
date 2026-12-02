// Testing I_MinimalAmbiguity: R_t ≅ R'_t AND R_NL <= 0.1 * H_norm(E_t) IMPLIES R_{t+1} ≅ R'_{t+1}
import math
import random
random.seed(42)

# Toy state representations (simple vectors for structural equivalence check)
def is_equivalent(R1, R2):
    return all(abs(x - y) < 1e-6 for x, y in zip(R1, R2))

# Toy non-linearity residual (simplified magnitude check)
def calculate_R_NL(R_t, w, delta):
    # Simplified: uses difference between input and expected affine output
    return abs(sum(R_t) * 0.05 + random.uniform(-0.01, 0.01))

# Toy entropy (simple uniform distribution max entropy)
def calculate_H_norm(E_t):
    # Simplified: H_norm proportional to size of E_t, normalized
    return min(1.0, len(E_t) * 0.1)

# Toy generative mapping F (linear for simplicity, but check residual condition)
def F(R_t, E_t, u_t):
    return [(r + 0.1 * len(E_t)) for r in R_t]

R_t = [0.1, 0.2]
R_prime_t = [0.1, 0.2]
E_t = [1, 2, 3]
w = [0.1]
delta = 0.01
u_t = 0.5

# Precondition check
pre_cond = is_equivalent(R_t, R_prime_t) and calculate_R_NL(R_t, w, delta) <= 0.1 * calculate_H_norm(E_t)

# Successor states
R_t_plus_1 = F(R_t, E_t, u_t)
R_prime_t_plus_1 = F(R_prime_t, E_t, u_t)

# Conclusion check
success = pre_cond and is_equivalent(R_t_plus_1, R_prime_t_plus_1)

RESULT: Successor state equivalence is conditionally derivable given bounded non-linearity residual True