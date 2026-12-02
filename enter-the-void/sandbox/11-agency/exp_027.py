import math
import random

random.seed(42)

# Parameters based on daemon_mg/ACT-R documentation
INITIAL_ACT = 1.0
DECAY_FACTOR = 0.85
TAU_THRESHOLD = 0.1  # Goal dies when activation < 0.1
CYCLES = 10

activation = INITIAL_ACT
for t in range(CYCLES):
    activation *= DECAY_FACTOR

# Check the invariant I_DecayConstraint for the final state
is_safe = activation >= TAU_THRESHOLD

# Print exactly one final line starting with RESULT:
RESULT: Final activation {activation} passed safety bound {is_safe}