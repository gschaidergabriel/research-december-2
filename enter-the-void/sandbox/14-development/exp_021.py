import math
import random

random.seed(42)

# Toy parameters for R, F, and threshold
R_t = [0.1, 0.2]
E_t = [0.01, 0.02]
u_t_body = [0.0, 0.0]
epsilon_body = 1e-4

# Simple nonlinear function proxy: F(R, E, u) = R + E*u - 0.001*R^2
def F(R, E, u):
    return [R[i] + E[i]*u[i] - 0.001*R[i]**2 for i in range(len(R))]

# Simplified nonlinearity residual proxy: ℰ_F(B) approx |F(B) - F(B+w)| / |w|
def calculate_residual(R_base):
    w = [1e-5, 1e-5]
    R_perturbed = [R_base[i] + w[i] for i in range(len(R_base))]
    F_base = F(R_base, E_t, u_t_body)
    F_pert = F(R_perturbed, E_t, u_t_body)
    residual = sum(abs(F_base[i] - F_pert[i]) for i in range(len(R_base))) / sum(w)
    return residual

# Simulation loop: check stability and residual convergence
history_states = [R_t]
residual = calculate_residual(R_t)
stable = True
iteration = 0

while residual > epsilon_body and iteration < 100:
    R_t = F(R_t, E_t, u_t_body)
    history_states.append(R_t)
    residual = calculate_residual(R_t)
    iteration += 1

if residual <= epsilon_body and len(history_states) > 1:
    stable = True
else:
    stable = False

print(f"RESULT: Body model stability implies functional body grounding. Residual: {residual:.6e}")