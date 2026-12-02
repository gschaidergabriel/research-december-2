import random
import math

random.seed(42)

# Toy parameters reflecting the claim structure
H_t = 0.95  # Realized entropy (high)
H_norm_t = 0.80 # Normalized entropy
epsilon_drift = 0.05
tau = 10.0
rho_alpha_L = 1.0 # Example risk value
trust_region = 0.5

# Check the condition: H(R_t) > H_norm(R_t) + epsilon_drift
condition_met = H_t > H_norm_t + epsilon_drift

# Check the invariant I_EntropyBound
invariant_holds = H_norm_t <= 1.0 - rho_alpha_L / tau

# Simulate gradient estimate and safe projection application
grad_est_magnitude = 0.3
if condition_met:
    # Apply safe projection constraint (simplified clipping)
    delta_theta = min(grad_est_magnitude, trust_region)
else:
    delta_theta = grad_est_magnitude

result_message = f"RESULT: Condition met: {condition_met}, Invariant holds: {invariant_holds}, Delta_theta: {delta_theta:.4f}"
print(result_message)