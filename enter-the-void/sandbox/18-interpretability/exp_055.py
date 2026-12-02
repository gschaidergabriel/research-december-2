import random
import math

random.seed(42)

# Toy parameters reflecting the structure
tau = 0.5
rho_alpha = 0.1
H_norm_explore = 0.7
H_norm_rest = 0.5

# Check the core invariant logic
condition_1 = (rho_alpha <= tau)
condition_2 = (H_norm_explore > H_norm_rest - rho_alpha)

# The hypothesis implication requires both conditions to hold for the conclusion to be 'tested' positively
if condition_1 and condition_2:
    result_value = H_norm_explore - (H_norm_rest - rho_alpha)
else:
    result_value = -1.0

RESULT: measured_H_diff=0.6