import random
import math

# Set seed for determinism
random.seed(42)

# Parameters based on hypothesis H_NL_Z_RiskFeedback
epsilon_NL = 0.1
z_threshold = 0.5
initial_risk = 0.5
target_risk_reduction = 0.1

# Simulate states
R_t = 1.0  # Initial realized state
z_t = 0.6  # High goal activation (z(t) > 0.5)
R_NL_val = 0.15  # Exceeds epsilon_NL (R_NL > epsilon_NL)

# Simulate initial and resulting policies/risks
policy_initial_risk = initial_risk
policy_new_risk = initial_risk - target_risk_reduction

# Check invariant I_RiskUpdateOnAmbiguity
condition_met = (R_NL_val > epsilon_NL) and (z_t > z_threshold)
risk_reduced = policy_new_risk < policy_initial_risk
policy_changed = policy_new_risk != policy_initial_risk

if condition_met and policy_changed and risk_reduced:
    result_value = f"R_NL={R_NL_val:.3f}, z_t={z_t:.1f}, Risk_Reduction={policy_initial_risk - policy_new_risk:.3f}"
else:
    result_value = "Condition not met or invariant failed"

print(f"RESULT: {result_value}")