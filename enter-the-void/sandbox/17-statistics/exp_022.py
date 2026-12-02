import math
import random
random.seed(42)

# Toy parameters reflecting constraints
rho_alpha_val = 0.1
R_nl_val = 0.05
activation_t = 0.05 # Below 0.1 threshold
z_t = [0.1]
# Simulate bounded change: 0.1 * 0.85 = 0.085 (if decay was the only factor)
z_t1 = [0.11] # Test case slightly above theoretical bound but within allowed tolerance

# Calculate norms (simple L2 norm for toy vectors)
norm_diff = math.sqrt((z_t1[0] - z_t[0])**2)
bound_rhs = rho_alpha_val * R_nl_val

# Check the core invariant logic
is_bounded = norm_diff < bound_rhs

result_str = f"RESULT: {is_bounded} measured_norm={norm_diff:.4f} bound_rhs={bound_rhs:.4f}"
print(result_str)