import math
import random

random.seed(42)

tau = 0.5  # Catastrophic bound threshold
R_t = [0.1, 0.2]
E_t = [0.1]

# Simple bounded transition function F: R_{t+1} = R_t + E_t * 0.1
R_t_plus_1 = [R_t[i] + E_t[0] * 0.1 for i in range(len(R_t))]

# Calculate L2 norm of difference: ||R_{t+1} - R_t||
diff = [R_t_plus_1[i] - R_t[i] for i in range(len(R_t))]
norm_sq = sum(d*d for d in diff)
norm_diff = math.sqrt(norm_sq)

# Check hypothesis: ||R_{t+1} - R_t|| <= tau
is_bounded = norm_diff <= tau

result_str = f"RESULT: Norm difference {norm_diff:.4f} <= {tau} is {is_bounded}"
print(result_str)