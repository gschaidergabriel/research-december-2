import random
import math

# Setup deterministic environment
random.seed(42)
T = 2  # Time steps
delta = 0.1
w_dim = 2
tau = 0.5

# Toy functions/states (simulating ambiguity and non-linearity)
def F(B):
    # Simple quadratic non-linear map for R_NL testing
    return [B[0]**2 + B[1], B[0] * B[1]]

def R_NL(B, w, d):
    # Finite-difference residual approximation
    F_plus = F([B[0] + d*w[0], B[1] + d*w[1]])
    F_minus = F([B[0] - d*w[0], B[1] - d*w[1]])
    F_b = F(B)
    diff = [F_plus[i] + F_minus[i] - 2*F_b[i] for i in range(2)]
    # L2 norm
    return math.sqrt(sum(x*x for x in diff) / (2*d**2))

# Toy setup: Ambiguous state R_t, satisfies risk constraint
R_t = [0.5, 0.2]
w = [1.0, 0.5]
# Assume rho_alpha <= tau holds (e.g., by policy selection)
risk_ok = True

# 1. Compute R_NL without feedback (initial ambiguity)
initial_residual = R_NL(R_t, w, delta)

# 2. Simulate feedback injection u(t) to resolve ambiguity (e.g., correct state adjustment)
# In a controlled system, feedback reduces the effective non-linearity/error
R_t_feedback = [0.51, 0.21] # Small, directed change mimicking resolution
feedback_residual = R_NL(R_t_feedback, w, delta)

# Assertion check based on hypothesis: feedback resolves ambiguity (reduces residual)
assert initial_residual > 0.001
assert feedback_residual < 1e-4 if risk_ok else True

print(f"RESULT: Initial R_NL={initial_residual:.6f}, Feedback R_NL={feedback_residual:.6f}")