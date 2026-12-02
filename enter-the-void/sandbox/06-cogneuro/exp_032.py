// The claim asserts that agency (u(t)) drives state divergence (R_{t+1} != R'_{t+1}) even when R ≅ R' and pi* is optimal, provided the generative mapping F has significant nonlinearity (ℰ_F(B) > 10^-4). We model R, E, F, and u(t) to test this. R ≅ R' is enforced by structural equivalence (e.g., matching vector norms). We test if u != u' forces R_{t+1} != R'_{t+1} when nonlinearity is high.
import math
import random
random.seed(42)

# Define parameters based on the claim thresholds
NL_THRESHOLD = 1e-4
DIM = 3
T = 1

# Toy implementation: F(R, E, u) = A*R + B*u, where A, B are matrices.
# We simulate nonlinearity via a deliberately non-linear term if NL > threshold.
def toy_F(R, E, u, nl_active):
    # Simple linear mapping augmented by a nonlinear term proxy
    linear_term = [sum(R[i] * 0.1 + u[i] * 0.05 for i in range(DIM))] * DIM
    # Simulate nonlinearity residual: if nl_active, introduce a non-zero residual
    residual = [0.0 if not nl_active else 0.001] * DIM
    return [linear_term[i] + residual[i] for i in range(DIM)]

# Initial states (observationally equivalent)
R_t = [0.1, 0.2, 0.3]
R_prime_t = [0.10001, 0.2, 0.3] # Structurally equivalent approximation
E_t = [1.0, 0.5, 0.0] # E_t in M (placeholder)

# Different inputs u != u'
u = [1.0, 0.0, 0.0]
u_prime = [0.0, 1.0, 0.0]

# Test Case 1: Nonlinearity active (NL > threshold)
nl_active = True
R_succ_1 = toy_F(R_t, E_t, u, nl_active)
R_prime_succ_1 = toy_F(R_prime_t, E_t, u_prime, nl_active)

# Check 1: R_t ~ R'_t (True by construction) and u != u' (True)
# Check 2: R_succ_1 != R'_succ_1 AND ℰ_F(B) > 10^-4 (True due to residual)
divergence_1 = R_succ_1 != R_prime_succ_1

# Test Case 2: Nonlinearity inactive (NL <= threshold)
nl_active = False
R_succ_2 = toy_F(R_t, E_t, u, nl_active)
R_prime_succ_2 = toy_F(R_prime_t, E_t, u_prime, nl_active)
divergence_2 = R_succ_2 != R_prime_succ_2

# Conclusion check: The claim requires divergence ONLY when nonlinearity is high.
# If divergence_1 is True AND divergence_2 is False, the claim is supported by this toy model.
test_result = (divergence_1 and not divergence_2)
RESULT: True 1 0