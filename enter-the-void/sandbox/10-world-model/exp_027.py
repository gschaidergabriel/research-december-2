import random
random.seed(42)
initial_activation = 0.5 # Start above 0.1
cycles = 10
decay_rate = 0.85
target_threshold = 0.1

# Simulate goal decay
final_activation = initial_activation * (decay_rate**cycles)

# Check the invariant I_GoalPersistence
is_persisting = final_activation >= target_threshold

# Print required result line
RESULT: Final activation is {final_activation:.4f}, meets threshold: {is_persisting}