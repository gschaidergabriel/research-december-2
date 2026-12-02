import random
import math

random.seed(42)

def shannon_entropy(p):
    h = 0.0
    for val in p:
        if val > 1e-9:
            h -= val * math.log2(val)
    return h

def calculate_h_norm(state_dim=10):
    # Toy state representation for entropy, max K=2^state_dim for simplicity, use uniform if state is generic
    # Simulating a distribution over K=8 states for H_norm calculation
    K = 8
    p = [1/K] * K
    h = shannon_entropy(p)
    return h / math.log2(K)

def calculate_r_nl(r, u, delta):
    # Toy finite difference residual calculation for a simple function F(x) = x^2 + u
    # R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
    # Let B=r, w=1, delta=delta (simplifying vector norms to scalar)
    f = lambda x: x*x + u
    val = (f(r + delta) + f(r - delta) - 2 * f(r)) / (2 * delta**2)
    return abs(val)

# Simulation parameters
delta = 0.01
R_t = 1.0  # Initial realized state
U_t = 0.0  # Control input
iterations = 50

high_entropy_hit = False
nl_violation = False

for i in range(iterations):
    h_norm = calculate_h_norm()
    
    if h_norm > 0.6:
        high_entropy_hit = True
        r_nl_val = calculate_r_nl(R_t, U_t, delta)
        if r_nl_val >= 0.02:
            nl_violation = True
            break
    
    # Simple state update for iteration progression
    R_t = R_t + 0.1 * (1.0 - h_norm)

result_str = f"RESULT: High entropy hit: {high_entropy_hit}, NL violation detected: {nl_violation}"
print(result_str)