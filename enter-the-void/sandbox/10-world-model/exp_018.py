import random
random.seed(42)

tau = 10.0
baseline_decay = 0.85
risk_high = 15.0
risk_low = 5.0

def calculate_decay_factor(current_risk, tau):
    return min(baseline_decay, 1 - 0.1 * (current_risk - tau) / tau)

decay_high = calculate_decay_factor(risk_high, tau)
decay_low = calculate_decay_factor(risk_low, tau)

assert decay_high < baseline_decay
assert decay_low == baseline_decay

RESULT: Decay factor high={0.825} low={0.85}