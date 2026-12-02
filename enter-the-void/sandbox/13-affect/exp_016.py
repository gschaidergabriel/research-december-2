// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters reflecting the threshold claim
R_NL_val = 0.6  # > 0.5 * H_norm (assuming H_norm ~ 1.0)
H_norm_val = 1.0
novelty_val = 0.2 # > 0.1
rho_alpha_val = 0.1 # < tau (assuming tau > 0.1)
tau_val = 0.5

# Simplified calculation mimicking the policy choice
explore_condition = R_NL_val > 0.5 * H_norm_val and novelty_val > 0.1
risk_ok = rho_alpha_val <= tau_val

if explore_condition and risk_ok:
    policy_choice = "Exploration"
elif not explore_condition and risk_ok:
    policy_choice = "Rest/Consolidate"
else:
    policy_choice = "Give Up (Risk Exceeded)"

RESULT: Policy determined as {policy_choice}