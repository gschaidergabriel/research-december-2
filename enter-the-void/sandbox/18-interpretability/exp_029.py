import random
import math

# Seed for determinism
random.seed(42)

# Parameters based on daemon_mg: activation *= 0.85
BASE_DECAY_FACTOR = 0.85
NOVELTY_THRESHOLD = 0.05
ACT_THRESHOLD = 0.1

# Test case 1: Low Novelty (testing acceleration)
novelty_low = 0.01
# Assume acceleration eta_decay is positive, so factor > 0.85
# Test deviation: 0.86 instead of 0.85
decay_factor_low = 0.86
activation_start = 0.5
new_activation_low = activation_start * decay_factor_low

# Test case 2: High Novelty (testing baseline decay)
novelty_high = 0.5
decay_factor_high = BASE_DECAY_FACTOR
new_activation_high = activation_start * decay_factor_high

# Check if acceleration occurred (new_low < new_high implies factor_low < factor_high, which is false)
# The claim predicts *faster* decay (smaller resulting activation) when novelty is low.
assert new_activation_low < new_activation_high, "Decay did not accelerate at low novelty"

# Final numerical check
result_str = f"RESULT: Low_Novelty_Activation={new_activation_low:.4f}, High_Novelty_Activation={new_activation_high:.4f}"
print(result_str)