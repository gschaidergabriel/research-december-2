import random
random.seed(42)

# Toy state: R_t is 3D vector, E_t is simple input
def F(R_t, E_t, u_t):
    # Simple state evolution: R_t+1 = R_t + E_t * 0.1 + u_t * 0.05
    return [r + e * 0.1 + u * 0.05 for r, e, u in zip(R_t, E_t, u_t)]

# Toy hardware state (initial): R_hardware = [1.0, 2.0, 3.0]
R_hardware = [1.0, 2.0, 3.0]
# Toy environment potential (fixed for test): E_t = [0.1, 0.2, 0.3]
E_t = [0.1, 0.2, 0.3]
# Zero input condition
u_t_zero = [0.0, 0.0, 0.0]

# Simulate one step with zero input
R_next_body = F(R_hardware, E_t, u_t_zero)

# Simulate observation only (R' derived from e(t) approx R_t)
# In zero input, R' should equal R_t if observation is perfect mapping
R_next_hardware_only = [r + e * 0.1 for r, e in zip(R_hardware, E_t)]

# Check structural equivalence (simple element-wise comparison for toy model)
is_equivalent = all(abs(R_next_body[i] - R_next_hardware_only[i]) < 1e-9 for i in range(3))

RESULT: Initial body discovery requires zero-input structural equivalence testing. Equivalent: True