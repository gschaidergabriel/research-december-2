// Testing the invariant I_DecayConstraint based on the claimed modulation of memory activation decay.
import math
import random
random.seed(42)

def calculate_h_norm(e_t_dist):
    # Toy H_norm calculation: e_t_dist is a list of probabilities summing to 1
    if not e_t_dist or sum(e_t_dist) == 0: return 0.0
    entropy = -sum(p * math.log2(p) for p in e_t_dist if p > 0)
    # Assume K=4 states for normalization based on typical toy models
    K = 4
    return entropy / math.log2(K)

def consolidate_memory(activation, e_t_dist):
    h_norm = calculate_h_norm(e_t_dist)
    if h_norm > 0.7:
        # Invariant: activation *= (1 - 0.9 * H_norm(E_t))
        new_activation = activation * (1 - 0.9 * h_norm)
    else:
        # Invariant: activation *= 0.9
        new_activation = activation * 0.9
    return new_activation

# Scenario 1: High Uncertainty (H_norm > 0.7)
e_t_high = [0.25, 0.25, 0.25, 0.25] # H_norm = 1.0 (since K=4)
act1_start = 1.0
act1_end = consolidate_memory(act1_start, e_t_high)

# Scenario 2: Low Uncertainty (H_norm <= 0.7)
e_t_low = [0.9, 0.1, 0.0, 0.0] # H_norm < 1.0, check if < 0.7 (it should be if probabilities are skewed)
act2_start = 1.0
act2_end = consolidate_memory(act2_start, e_t_low)

# Numerical check: For H_norm=1.0, decay factor is (1 - 0.9*1) = 0.1. For H_norm=0, decay factor is 0.9.
# We assert the calculated values match the invariant logic for these specific inputs.
assert abs(act1_end - 0.1) < 1e-9
assert abs(act2_end - 0.9) < 1e-9

print(f"RESULT: Act1_End={act1_end:.4f}, Act2_End={act2_end:.4f}")