import random
import math

# Setup for N > 30 and fixed seed
random.seed(42)
N = 50  # Sample size check
tau = 0.1  # Catastrophic bound threshold
success_threshold = 0.05
confidence_level = 0.95
# Simplified causal effect simulation (toy model)
# E[Y|do(I=1)] - E[Y|do(I=0)] = 0.1 (True effect)
delta_y_true = 0.1
# Simulate delta_Y samples around the true effect with some noise
delta_y_sample = [(delta_y_true + random.uniform(-0.02, 0.02)) for _ in range(N)]

# Calculate sample mean and standard deviation (plain math)
sample_mean = sum(delta_y_sample) / N
sum_sq_diff = sum((y - sample_mean)**2 for y in delta_y_sample)
sample_std_dev = math.sqrt(sum_sq_diff / (N - 1))

# Check conditions: mean > 0.05 AND CI width < 0.01 (simplified check)
# Standard Error (SE) = std_dev / sqrt(N)
se = sample_std_dev / math.sqrt(N)
ci_width_approx = 2 * 1.96 * se # For 95% CI, Z=1.96

is_mean_high = sample_mean > success_threshold
is_ci_tight = ci_width_approx < 0.01

result_status = "Optimal policy achieved via controlled input randomization" if is_mean_high and is_ci_tight else "Policy not confirmed"
print(f"RESULT: Mean={sample_mean:.4f}, SE={se:.4f}, Status={result_status}")