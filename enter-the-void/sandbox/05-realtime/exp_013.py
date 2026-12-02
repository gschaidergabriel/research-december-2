// comment line (free prose lives here)
import math
import random
random.seed(42)
def toy_daemon(R_t, u_t, tau):
    # Simple state update R_{t+1} = F(R_t, E_t, u_t) proxy
    R_next = R_t + u_t * 0.1
    # Proxy for L(w) and rho_alpha: risk increases with state magnitude
    risk = abs(R_next - 5.0)
    # Check invariant I_ControlledRiskBound: rho_alpha <= tau
    return R_next, risk <= tau

# Initial state R_0 and inputs
R_initial = 1.0
u_input = 1.0
tau_bound = 0.5

# Run one controlled step
R_final, bound_satisfied = toy_daemon(R_initial, u_input, tau_bound)

RESULT: R_final={:.4f} bound_satisfied={}