import random
import math

random.seed(42)

# Toy state initialization (R_t, R'_t differ only in hardware 0-7)
R_t = [0.1] * 64
R_t[0] = 0.101  # Minimal hardware change
R_t_prime = list(R_t)
R_t_prime[0] = 0.102

# Toy attention weights (w_t, w'_t) - simplified to 16-31
w_t = [0.1] * 32
w_t_prime = list(w_t)

# Simplified generative map F: Attention is a linear (but non-trivial) function of Hardware
# f_attn = 2 * Hardware[0] + Noise
def F_attn(hardware_vec):
    return 2.0 * hardware_vec[0] + random.uniform(-0.001, 0.001)

# Simulate the transition to get w_t and w'_t based on R_t and R'_t
w_t_sim = F_attn(R_t[:8])
w_t_prime_sim = F_attn(R_t_prime[:8])

# Calculate difference in attention weights (simplified to the first component for test)
diff_w = abs(w_t_sim - w_t_prime_sim)

# Check hypothesis condition: ||w_i(t) - w'_i(t)|| > 1e-4 for some i in [16, 31]
hypothesis_met = diff_w > 1e-4

# Note: Full structural equivalence R ≅ R' check is impossible without the full F and Obs.
# We rely on the explicit state difference in R_t vs R'_t and the functional dependence.

result_val = diff_w

print(f"RESULT: {hypothesis_met} {result_val}")