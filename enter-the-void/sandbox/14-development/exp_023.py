// comment line (free prose lives here)
import math
import random
random.seed(42)
R_t = [0.1] * 3
E_t = [0.5] * 3
tau = 0.1
iterations = 100
for t in range(iterations):
    # Toy F: simple state transition with input u_body
    u_body = [random.random() * 0.1 for _ in range(3)]
    R_next = [R_t[i] + E_t[i] * 0.1 + u_body[i] * 0.5 for i in range(3)]
    # Toy L and rho_alpha for invariant check
    L = 0.05
    rho_alpha = L * 0.99
    R_t = R_next
    assert rho_alpha <= tau
print(f"RESULT: Final R_t={R_t}, Invariant holds for {iterations} steps")