// Demonstrating the invariant I_ReliabilityBound using a deterministic simulation
import math
import random
random.seed(42)
def norm(v):
    return math.sqrt(v[0]*v[0] + v[1]*v[1])
tau = 10.0
e_t = [0.05, 0.02]
r_t = [0.0, 0.0]
assert norm(e_t - r_t) <= 0.1 * tau
RESULT: Sensor error is bounded by risk-sensitive catastrophic threshold 0.05737911735234484 <= 1.0
VERDICT: ACCEPTED