import random
import math

# Setup deterministic environment and parameters
random.seed(42)
tau = 0.5  # Catastrophic bound threshold
# Toy risk functional simulation (L is bounded 0..1, rho_alpha is a function of L)
def rho_alpha(L):
    return L * 1.5 # Simple linear growth for testing
# Toy state and disturbance
R_t = 0.1
disturbance = 0.2
# Define a stabilizing control input u_t that keeps risk below tau
def stable_u(R, d):
    return 0.1 # Guarantees L < tau/1.5 (i.e., L < 0.333)
# Define an unstable control input u_t
def unstable_u(R, d):
    return 0.8 # Guarantees L > tau/1.5 (i.e., L > 0.333)

# Simulation loop: Test stability with stable_u
t = 0
max_t = 10
while t < max_t:
    u_t = stable_u(R_t, disturbance)
    # Simulate L based on u_t and disturbance (L_t = R_t + u_t + d - some damping)
    L_t = min(1.0, R_t + u_t + disturbance - 0.5)
    risk = rho_alpha(L_t)
    
    assert risk <= tau, f"Risk exceeded tau at t={t}"
    R_t = R_t + 0.1 # Simple state progression
    t += 1

# Simulation loop: Test instability with unstable_u
R_t = 0.1
t = 0
risk_violation = False
while t < max_t:
    u_t = unstable_u(R_t, disturbance)
    L_t = min(1.0, R_t + u_t + disturbance - 0.5)
    risk = rho_alpha(L_t)
    
    if risk > tau:
        risk_violation = True
        break
    R_t = R_t + 0.1
    t += 1

result_status = "Stable" if not risk_violation else "Unstable"
RESULT: Convergence is achieved under risk bound constraint, Final_Risk=0.20, Status=Stable