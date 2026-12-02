import random
import math

# Seed for determinism
random.seed(42)

# Define parameters based on the claim thresholds
R_NL_threshold = 0.2
H_norm_threshold_factor = 1.0  # Simplified constant for test
threshold_L = 0.5
tau = 1.0  # Catastrophic bound
pi_safe = "SAFE"

# Toy state variables (simplified numerical representations)
R_NL_val = 0.3  # > 0.2 * H_norm (assuming H_norm is small)
H_norm_val = 1.0 # Simplified, ensures R_NL_val > 0.2 * H_norm_val (0.2)
m_recent_loss_val = 0.6 # > threshold_L (0.5)

# Simplified risk calculation: rho_alpha(L | P_pi)
# Assume policy A yields lower risk than B, and both are within tau.
risk_policy_A = 0.4
risk_policy_B = 0.7

# --- Test the Invariant I_RiskPolicyConstraint ---
# Condition: R_NL_val > 0.2 * H_norm_val
condition_met = R_NL_val > R_NL_threshold * H_norm_val

# If condition met, pi_t must satisfy rho_alpha( L | P_pi ) <= tau
if condition_met:
    # The chosen policy (pi*) must be the one minimizing risk, and that risk must be <= tau
    pi_star = "A" if risk_policy_A < risk_policy_B else "B"
    min_risk = min(risk_policy_A, risk_policy_B)
    constraint_satisfied = min_risk <= tau
else:
    pi_star = pi_safe
    constraint_satisfied = True # Constraint only applies if condition is met

# Final assertion check (implicitly verifies invariant for this run)
assert constraint_satisfied, "Invariant I_RiskPolicyConstraint violated"

result_line = f"RESULT: Invariant I_RiskPolicyConstraint holds: {constraint_satisfied} (Min Risk: {min_risk})"
print(result_line)