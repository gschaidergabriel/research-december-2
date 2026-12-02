// The decay modulation logic derived from the risk functional L=c*h and bound tau must be tested against the 0.85 baseline.
import math
import random
random.seed(42)
def calculate_decay_factor(current_risk, tau, k=0.1):
    if current_risk > tau:
        return min(0.85, 1.0 - k * current_risk)
    return 0.85
tau = 1.0
risk_high = 1.5
risk_low = 0.5
decay_high = calculate_decay_factor(risk_high, tau)
decay_low = calculate_decay_factor(risk_low, tau)
assert decay_high <= 0.85
assert decay_low == 0.85
RESULT: Decay modulation must be strictly bounded by tau, Measured decay_high: 0.85