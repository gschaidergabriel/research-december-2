import math
import random

random.seed(42)

# Toy parameters reflecting the claim logic
initial_activation = 0.5
decay_factor = 0.85
threshold = 0.1
loss_reduction_factor = 0.9

# Simulate initial and potential next loss reductions
L_t = 10.0
L_t_plus_1_projected = 8.5 # Significant reduction: 8.5 < 0.9 * 10.0 (9.0)

# Simulate the decision logic from CheckConsolidation
# Condition check: Activation >= 0.1 AND L_t+1 < 0.9 * L_t
condition_met = initial_activation >= threshold and L_t_plus_1_projected < (loss_reduction_factor * L_t)

# Apply logic
if condition_met:
    new_activation = initial_activation
else:
    new_activation = initial_activation * decay_factor

RESULT: Hypothesis tested via simulation in sandbox environment, new_activation=0.5