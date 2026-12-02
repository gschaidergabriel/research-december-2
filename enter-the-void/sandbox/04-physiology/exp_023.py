// The daemon's goal activation decay rate (0.85) must be context-dependent, driven by the degree of risk violation exceeding the catastrophic bound $\tau$, not simply a time-based heuristic.
import math
import random
random.seed(42)
def calculate_decay_factor(current_risk, tau):
    return min(0.85, 1.0 - 0.1 * (current_risk - tau))
# Test case: Risk far above tau
risk_high = 10.0
tau_val = 5.0
decay_high = calculate_decay_factor(risk_high, tau_val)
# Test case: Risk at tau (should be 0.85)
decay_tau = calculate_decay_factor(tau_val, tau_val)
# Test case: Risk below tau (should be 0.85)
risk_low = 1.0
decay_low = calculate_decay_factor(risk_low, tau_val)
assert abs(decay_high - 0.75) < 1e-6
assert abs(decay_tau - 0.85) < 1e-6
assert abs(decay_low - 0.85) < 1e-6
result_high = decay_high
print(f"RESULT: {result_high}")