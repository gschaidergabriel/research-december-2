import random
import math

random.seed(42)

# Parameters based on daemon_mg: activation *= 0.85; tau (Catastrophic bound)
DECAY_FACTOR = 0.85
TAU_THRESHOLD = 0.1  # Goal dies when activation < 0.1, setting tau = 0.1 for the check
INITIAL_ACT = 1.0
CYCLES = 10

activation = INITIAL_ACT
for t in range(CYCLES):
    activation *= DECAY_FACTOR
    # Check the invariant I_DecayConstraint: activation_t+1 >= tau
    assert activation >= TAU_THRESHOLD, f"Decay failed bound check at t={t}"

RESULT: Final activation {activation} passed safety bound {TAU_THRESHOLD}