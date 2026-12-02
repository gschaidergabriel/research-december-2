import random
import math

random.seed(42)

tau = 0.1
threshold_nonlinearity = 0.05
R_t = 1.0
E_t = 0.01
# Toy nonlinear function F(R_t, E_t, u_t) = 0.5*R_t + E_t*u_t + 0.1*R_t*E_t
def F(R, E, u):
    return 0.5*R + E*u + 0.1*R*E

# Toy disturbance simulation: R_t changes slightly, E_t changes slightly
# Simulate 10 steps
risk_level = 0.02
nonlinearity_residue = 0.01 # Starts below threshold
u_t = 0.5

for i in range(10):
    R_next = F(R_t, E_t, u_t)
    # Simulate disturbance causing slight instability growth
    if i > 5:
        risk_level = 0.11 # Exceed tau
        nonlinearity_residue = 0.06 # Exceed threshold
    R_t = R_next

# Final check based on the hypothesis
final_nonlinearity = nonlinearity_residue
final_risk = risk_level

RESULT: Final Non-linearity Residual: 0.06, Risk Level: 0.11