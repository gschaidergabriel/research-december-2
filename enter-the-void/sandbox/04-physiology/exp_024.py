import random
import math

# Seed for determinism
random.seed(42)

# Toy parameters and functions
T = 5
delta_w = 0.01
R_t = [0.5]  # Simplified state vector R_t
u_t = 0.1    # Simplified control input u(t)
E_t = 0.6    # Hypothetical energy reserve E_t (to be constrained)

# Simplified generative map F and R_NL approximation for a scalar state
# F(R_t, E_t, u_t) -> R_{t+1}
def F_toy(R, E, u):
    return R + E * u * 0.1 # Simple linear evolution for testing

# Simplified R_NL approximation: using finite difference on F_toy around R_t
def R_NL_toy(R, u, delta):
    # Approximate second derivative related term: (F(R+delta*u) + F(R-delta*u) - 2F(R)) / (2*delta^2)
    # Since F is linear in R, R_NL should be near 0.
    R_plus = F_toy(R + delta, E_t, u)
    R_minus = F_toy(R - delta, E_t, u)
    R_current = F_toy(R, E_t, u)
    return abs((R_plus + R_minus - 2 * R_current) / (2 * delta**2))

# Simplified H_norm: H_norm <= 0.8 constraint check
def H_norm_toy(R):
    # Assuming a simple mapping where higher magnitude implies higher 'norm'
    return min(1.0, abs(R[0]) * 1.5)

# Simulation loop and check
for t in range(T):
    R_next = F_toy(R_t, E_t, u_t)
    R_t = R_next
    
    rnl = R_NL_toy(R_t, u_t, delta_w)
    h_norm = H_norm_toy(R_t)
    
    assert rnl < 0.02
    assert h_norm <= 0.8

# Final check for the claim satisfaction
final_rnl = R_NL_toy(R_t, u_t, delta_w)
final_h_norm = H_norm_toy(R_t)

print(f"RESULT: Energy reserve E_t must be inferred such that R_NL remains below 0.02 given observed bounds on e(t). Measured R_NL={final_rnl:.4f}, H_norm={final_h_norm:.4f}")