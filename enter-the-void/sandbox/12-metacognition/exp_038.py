// The hypothesis H_GRF_Stability tests if the uncontrolled evolution R_{t+1} (driven by E_t) is observationally equivalent to the controlled evolution R'_{t+1} (driven by u(t)) when R_t is the starting state. This requires simulating a minimal state space and testing R ≅ R' on a small, discrete set of observable differences. Given the complexity of R ≅ R' (isomorphism preservation), we test structural equivalence on the simplest observable: the state vector hash/sum remaining invariant under minimal perturbation, under high uncertainty (random E_t). We add an observation step to check this stability.
import random
import math

# Seed for determinism
random.seed(42)

# Minimal state representation (e.g., 3 dimensions)
STATE_DIM = 3
T = 5
# Toy generative mapping F: R_{t+1} = R_t + E_t (simplest non-trivial form)
def F(R, E):
    return [R[i] + E[i] for i in range(STATE_DIM)]

# Toy control input u(t) for R'
def U(R):
    # Simple control to counteract E, aiming for R' ~ R
    return [-0.1] * STATE_DIM

# Minimal E_t (Potential) simulation: high uncertainty = large variance in E_t
def generate_E():
    return [random.uniform(-1.0, 1.0) for _ in range(STATE_DIM)]

# Structural Equivalence Proxy (R ≅ R'): Check if the sum of components is within a small threshold (0.01)
def is_structurally_equivalent(R1, R2):
    return abs(sum(R1) - sum(R2)) < 0.01

# Simulation
R_t = [1.0, 1.0, 1.0]
all_equivalent = True
for t in range(T):
    E_t = generate_E()
    # Uncontrolled trajectory
    R_t_plus_1 = F(R_t, E_t)
    # Controlled trajectory
    u_t = U(R_t)
    R_prime_t_plus_1 = [R_t[i] + u_t[i] for i in range(STATE_DIM)]
    # Check hypothesis
    if not is_structurally_equivalent(R_t_plus_1, R_prime_t_plus_1):
        all_equivalent = False
    R_t = R_t_plus_1

# Result reporting
result_val = all_equivalent
print(f"RESULT: {result_val} {result_val}")