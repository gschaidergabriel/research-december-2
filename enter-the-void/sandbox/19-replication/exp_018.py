import random
import math

random.seed(42)

# Toy parameters mirroring the claim
tau = 0.5
k = 0.2
baseline_decay = 0.85

def calculate_decay_factor(current_risk, tau_val):
    # Corresponds to I_RiskDecoupling
    if current_risk > tau_val:
        return 1.0 - 0.1 * current_risk
    return baseline_decay

# Test case: risk slightly above tau
test_risk_high = 0.6
decay_high = calculate_decay_factor(test_risk_high, tau)

# Test case: risk below tau
test_risk_low = 0.2
decay_low = calculate_decay_factor(test_risk_low, tau)

# Check boundary condition consistency (must be bounded by 0.85 if below tau)
assert decay_low == baseline_decay

# Print required result format
result_str = f"RESULT: Decay factor high {decay_high:.2f} | Decay factor low {decay_low:.2f}"
print(result_str)