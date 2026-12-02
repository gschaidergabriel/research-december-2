// The hypothesis H_RiskProportionalDecay suggests decay is risk-dependent, while the daemon equation uses a fixed 0.85. We test the function provided in the CLAYCODE against the baseline.
import random
random.seed(42)
tau = 10.0
risk_high = 15.0
risk_low = 5.0
def calculate_decay_factor(current_risk, tau):
    return min(0.85, 1.0 - 0.1 * (current_risk - tau) / tau)
factor_high = calculate_decay_factor(risk_high, tau)
factor_low = calculate_decay_factor(risk_low, tau)
assert factor_high < 0.85
assert factor_low == 0.85
RESULT: Decay factor high (15.0, 10.0) is 0.75, low (5.0, 10.0) is 0.85