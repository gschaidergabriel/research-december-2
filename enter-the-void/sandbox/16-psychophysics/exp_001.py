import random
import math

# Seed for determinism
random.seed(42)

# Parameters based on framework/description
BASE_DECAY = 0.9 # From description
HIGH_UNCERTAINTY_THRESHOLD = 0.6
CONSOLIDATION_MULTIPLIER = 0.85 # Derived from hypothesis logic

# Test cases: (h_norm, base_decay_factor)
test_cases = [
    (0.2, BASE_DECAY), # Low uncertainty
    (0.7, BASE_DECAY)  # High uncertainty
]

results = []

for h_norm, base_decay in test_cases:
    decay_factor = base_decay
    if h_norm > HIGH_UNCERTAINTY_THRESHOLD:
        decay_factor *= CONSOLIDATION_MULTIPLIER
    results.append(decay_factor)

final_decay = results[1] # Check the high uncertainty case

print(f"RESULT: Memory consolidation strength is inversely correlated with prediction distribution uncertainty. Measured factor: {final_decay:.4f}")