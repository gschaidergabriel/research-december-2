import random
import math

random.seed(42)

def shannon_entropy(p):
    h = 0.0
    for val in p:
        if val > 1e-9:
            h -= val * math.log2(val)
    return h

def normalize_entropy(h, k=4):
    return h / math.log2(k)

# Toy state: 4 possible outcomes (K=4)
K = 4
H_norm_threshold = 0.8

# Simulate a transition: R_t -> R_{t+1}
# R_t distribution (Input): uniform, H_norm(R_t) is low
p_t = [0.25, 0.25, 0.25, 0.25]
h_t = shannon_entropy(p_t)
norm_t = normalize_entropy(h_t, K)

# Simulate F(R_t, E_t) resulting in R_{t+1} distribution
# R_{t+1} distribution (Successor): skewed, high entropy configuration simulated
# Test case that might violate the bound if applied to R_t, but validates R_{t+1} check
p_t1 = [0.1, 0.1, 0.3, 0.5] # Sums to 1.0
h_t1 = shannon_entropy(p_t1)
norm_t1 = normalize_entropy(h_t1, K)

# Check the claim: H_norm(R_{t+1}) <= 0.8
is_stable = norm_t1 <= H_norm_threshold

result_val = f"Successor_H_norm={norm_t1:.4f}, Stable={is_stable}"
print(f"RESULT: {result_val}")