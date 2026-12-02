import math, random
random.seed(42)
def calculate_decay_factor(current_risk, tau):
    if current_risk > tau:
        return 1.0 - 0.1 * current_risk
    return 0.85
# Test case: risk slightly above tau
tau_val = 0.5
risk_val = 0.6
decay = calculate_decay_factor(risk_val, tau_val)
assert abs(decay - 0.94) < 1e-6
# Test case: risk below tau
risk_val_low = 0.4
decay_low = calculate_decay_factor(risk_val_low, tau_val)
assert abs(decay_low - 0.85) < 1e-6
RESULT: Decay modulation factor at risk 0.6/tau 0.5 is 0.94