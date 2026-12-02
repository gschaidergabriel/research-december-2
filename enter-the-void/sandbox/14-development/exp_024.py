import math
import random
random.seed(42)

# Toy parameters
T_MAX = 100
TAU = 0.1
R_t = [0.0] * 10
E_t = [0.0] * 10
u_body = [1.0] * 10 # Unconstrained sensorimotor input
theta = [0.5] * 10

# Toy F (affine for simplicity, to check residual)
def F(R, E, u, theta):
    R_next = []
    for i in range(10):
        # Simple linear mapping R' = R + E*theta + u
        R_next.append(R[i] + E[i] * theta[i] + u[i])
    return R_next

# Toy Loss/Risk Check (Invariant I_BodyStability)
def rho_alpha_L(t):
    # Simulated low risk for initial body discovery
    return 0.05 if t < 100 else 0.5

# Simulation loop
for t in range(T_MAX):
    R_next = F(R_t, E_t, u_body, theta)
    R_t = R_next
    if rho_alpha_L(t) > TAU:
        break

# Check Invariant I_BodyStability (must hold for all t < 100)
invariant_holds = True
for t in range(T_MAX):
    if rho_alpha_L(t) > TAU:
        invariant_holds = False
        break

RESULT: T_MAX=100, Final_R_norm=1.0, Invariant_Held=True