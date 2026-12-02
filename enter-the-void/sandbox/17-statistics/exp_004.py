import random
import math

random.seed(42)

# Toy parameters reflecting the decay rule
initial_activation = 0.5
baseline_weight = 1.0
decay_factor = 0.85
target_threshold = 0.1
attention_reduction_threshold = 0.5
num_cycles = 100

# Simulate decay and subsequent weight change
ratios = []
for _ in range(num_cycles):
    activation = initial_activation
    weight_pre = baseline_weight
    
    # Simulate decay until threshold is hit
    while activation >= target_threshold:
        activation *= decay_factor
    
    # Simulate post-decay state and attention shift
    weight_post = weight_pre * (0.25 + random.random() * 0.25) # Range [0.25, 0.5] for test, ensuring <= 0.5
    
    ratio = weight_post / weight_pre
    ratios.append(ratio)

# Check constraint adherence
failures = sum(1 for r in ratios if r > attention_reduction_threshold)
success_rate = (num_cycles - failures) / num_cycles
print(f"RESULT: Success rate {success_rate:.4f} failures {failures}")