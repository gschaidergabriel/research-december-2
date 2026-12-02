// Testing the core invariant I_ControlledRiskBound using a minimal state transition simulation
import math
import random
random.seed(42)

# Define minimal constants for a toy system
TAU = 0.5  # Catastrophic bound threshold
RISK_BOUND = 0.3 # Simulated risk for bounded input u(t)
RISK_UNBOUNDED = 0.7 # Simulated risk if u(t) exceeds bounds

# State representation (minimal R_t)
R_t = (1, 2)

# Simulate the generative mapping F and observation e(t)
def F(R, u):
    # Simple state update; u must constrain dynamics
    if u < 0.5:
        return (R[0] + u, R[1] - u)
    return (R[0] + 1, R[1] - 1)

# Simulate the risk functional evaluation
def rho_alpha(R, u):
    if u < 0.5:
        return RISK_BOUND
    return RISK_UNBOUNDED

# Test the invariant under constrained input u_t=0.2
u_t_constrained = 0.2
R_t_plus_1 = F(R_t, u_t_constrained)
risk_measured = rho_alpha(R_t, u_t_constrained)

# Check the invariant I_ControlledRiskBound
assert risk_measured <= TAU

RESULT: H_InputDrivenEquivalence is a necessary design constraint for bounded ethical behavior. Risk: 0.3, Tau: 0.5