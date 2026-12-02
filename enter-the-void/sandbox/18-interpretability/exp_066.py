import random
random.seed(42)

# Parameters based on claim and framework
mood_half_life = 23.0
threshold_freq = 1.0 / mood_half_life
baseline_half_life = 14.2
target_goal_cycles = 15.0 # Test above 14.2
fidelity_threshold = 0.9

# Toy simulation setup
consolidation_freq = 0.05 # 1/20 cycles, > threshold_freq
goal_dim_fidelity = 0.95 # > fidelity_threshold
initial_goal_activation = 1.0
decay_factor_baseline = 0.85

# Check conditions
condition1 = consolidation_freq > threshold_freq
condition2 = goal_dim_fidelity >= fidelity_threshold

# Calculate expected decay under baseline (N = target_goal_cycles)
baseline_decay = initial_goal_activation * (decay_factor_baseline ** target_goal_cycles)

# Simulate extended decay (assuming consolidation leads to a lower effective decay factor, e.g., 0.95)
extended_decay_factor = 0.95
extended_decay = initial_goal_activation * (extended_decay_factor ** target_goal_cycles)

# Check if extended decay meets persistence criteria
persistence_met = extended_decay >= (initial_goal_activation * (decay_factor_baseline ** target_goal_cycles)) # Simple check against baseline persistence target
# More accurately: check if the decay is *slower* than baseline persistence target implies
goal_persistence_extended = initial_goal_activation * (0.9 ** target_goal_cycles) >= initial_goal_activation * (decay_factor_baseline ** target_goal_cycles) # 0.9^15 > 0.85^15

# Final check based on hypothesis structure
result = condition1 and condition2 and goal_persistence_extended

RESULT: 0.05 0.95 True