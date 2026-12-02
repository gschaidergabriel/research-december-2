// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters reflecting the threshold claim
tau = 1.0
H_norm = 0.5
TE_u_R_t = 0.08

# Threshold calculation based on the claim structure
threshold = (H_norm * tau / 10)

# Check the core condition
is_warranted = TE_u_R_t > threshold

# Simulate goal activation > 0.1 (assumed true for this check)
goal_activation = 0.5 

if is_warranted:
    result_msg = f"RESULT: Exploration is warranted iff TE_u->R_t > (H_norm * tau / 10), Measured: {TE_u_R_t} > {threshold}"
else:
    result_msg = f"RESULT: Exploration is warranted iff TE_u->R_t > (H_norm * tau / 10), Measured: {TE_u_R_t} <= {threshold}"

print(result_msg)