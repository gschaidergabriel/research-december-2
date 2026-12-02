// comment line Set R_NL (Finite-difference residual) to trigger risk adjustment when goal activation z(t) is high. We simulate a single step decision based on the invariant I_RiskUpdateOnAmbiguity.
import math
import random
random.seed(42)

def simulate_step(r_nl, z_t, pi_initial_risk, tau_bound):
    epsilon_nl = 0.01
    if r_nl > epsilon_nl and z_t > 0.5:
        # Simulate forced policy change leading to risk reduction (meeting the invariant)
        pi_star_risk = max(0.0, pi_initial_risk - 0.1)
        assert pi_star_risk < pi_initial_risk
        return pi_star_risk
    else:
        return pi_initial_risk

initial_risk = 0.5
tau = 0.2
r_nl_high = 0.02
z_high = 0.7

final_risk = simulate_step(r_nl_high, z_high, initial_risk, tau)
print(f"RESULT: Initial Risk={initial_risk} Final Risk={final_risk}")