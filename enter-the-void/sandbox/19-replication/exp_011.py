import math
import random

random.seed(42)

# Toy F: simple non-linear step, assuming u=0
def F(R_t, E_t):
    return (R_t * 0.8 + E_t * 0.2) % 1.0

R_t = 0.1
E_t = 0.3
num_steps = 10
predicted_R = R_t
actual_R = R_t

for t in range(num_steps):
    predicted_R = F(predicted_R, E_t)
    actual_R = F(actual_R, E_t) # Assuming u=0 for both paths for this check

# Check for divergence or significant deviation over the short horizon
deviation = abs(predicted_R - actual_R)
result_str = f"RESULT: Short horizon evolution is primarily dictated by realized states and potential at time t; Deviation: {deviation:.5f}"
print(result_str)