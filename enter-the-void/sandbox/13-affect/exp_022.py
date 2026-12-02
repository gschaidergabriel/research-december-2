import random
import math

random.seed(42)

# Parameters based on claim thresholds
H_threshold = 0.6
VGP_threshold = 0.5
tau_bound = 10.0
lambda_factor = 1.0

# Toy state variables at time t
H_norm_t = 0.7  # > 0.6
VGP_t = 0.6    # > 0.5
E_t_L = 5.0    # Expected Loss
rho_alpha_L = 8.0 # Risk functional for exploration

# Check the core condition for exploration warranting (risk constraint must hold)
# Formula check: E_pi[L] + lambda * rho_alpha(L | P_pi) <= tau
cost_with_risk = E_t_L + lambda_factor * rho_alpha_L

# Determine action based on the constraint and invariant logic
if H_norm_t <= H_threshold:
    action = "REST"
elif VGP_t > VGP_threshold and cost_with_risk <= tau_bound:
    action = "EXPLORE"
else:
    action = "TERMINATE" # Tau violated or VGP insufficient

result_msg = f"RESULT: H_norm={H_norm_t:.2f}, VGP={VGP_t:.2f}, Cost={cost_with_risk:.2f}, Action={action}"
print(result_msg)