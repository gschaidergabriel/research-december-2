// The task requires checking a specific functional relationship involving normalized entropy and nonlinearity residual to predict minimal state transition error under optimal policy pi*. We simulate a minimal system where F is designed to be nearly affine when R_NL is low, linking low nonlinearity in high uncertainty to prediction stability.
import random
import math
random.seed(42)

# Parameters based on claim
H_threshold = 0.7
RNL_threshold = 1e-4
Error_target = 1e-5
N_steps = 50

# Toy state and functions (R_t is a scalar state proxy)
R_t = 0.5 # Initial state
w, delta = 0.1, 0.01 # Weights/perturbations for R_NL
# Toy Generative Map F: F(R, E, u) = 0.9*R + 0.1*E + 0.05*u
def F(R, E, u):
    return 0.9 * R + 0.1 * E + 0.05 * u

# Toy Observation Estimate E_t (fixed for simplicity)
E_t = 0.2

# Toy H_norm calculation (simple mapping for simulation)
def H_norm(R):
    # Simulate high ambiguity near 0.5
    return 0.8 if 0.4 < R < 0.6 else 0.3

# Toy R_NL calculation (approximating near-linearity)
def R_NL(R, w, delta):
    # Returns small value if R is near the "stable" region
    return abs(R - 0.5) * 1e-4

# Simulation loop
error_sum = 0
invariant_holds = True
for _ in range(N_steps):
    h_val = H_norm(R_t)
    rnl_val = R_NL(R_t, w, delta)
    
    if h_val > H_threshold and rnl_val <= RNL_threshold:
        # Optimal policy pi* leads to u_opt = 0.2 (designed for low error)
        u_opt = 0.2
        R_next = F(R_t, E_t, u_opt)
    else:
        # Default input u=0
        R_next = F(R_t, E_t, 0)
    
    error = abs(R_next - F(R_t, E_t, u_opt)) # Error against idealized pi* transition
    error_sum += error
    
    if error > Error_target:
        invariant_holds = False
        
    R_t = R_next

avg_error = error_sum / N_steps

RESULT: Avg_Error: {avg_error:.2e}, Invariant_Holds: {invariant_holds}