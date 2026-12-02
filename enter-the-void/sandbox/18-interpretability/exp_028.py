import random
import math

random.seed(42)

# Parameters based on daemon_mg: decay factor = 0.85
DECAY_FACTOR = 0.85
NOVELTY_THRESHOLD = 0.05
ACT_THRESHOLD = 0.1

# Test scenario: Low novelty (0.02 < 0.05)
novelty_low = 0.02
initial_activation = 0.5

# Hypothetical acceleration factor (e.g., 0.1 increase)
# Based on hypothesis: activation *= 0.85 + eta_decay
eta_decay = 0.1

# Apply decay rule under low novelty
new_activation_low = initial_activation * (DECAY_FACTOR + eta_decay)

# Apply standard decay rule (for comparison, high novelty)
novelty_high = 0.5
new_activation_high = initial_activation * DECAY_FACTOR

# Check invariant (I_DecayThreshold): activation >= 0.1 => novelty >= 0.02
assert initial_activation >= ACT_THRESHOLD and novelty_low >= 0.02

# Check hypothesis logic: low novelty results in higher decay factor application
assert new_activation_low < new_activation_high

result_activation_low = new_activation_low
print(f"RESULT: Low_Novelty_Activation={result_activation_low:.4f}, High_Novelty_Activation={new_activation_high:.4f}")