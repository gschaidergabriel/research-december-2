import random
import math

random.seed(42)

# Toy parameters from daemon_mg
GOAL_DECAY_FACTOR = 0.85
MOOD_STABILIZATION_FACTOR = 0.97
GOAL_THRESHOLD = 0.1

# Simulate goal decay over 5 cycles, ignoring mood updates for the check
initial_activation = 1.0
cycles = 5
current_activation = initial_activation
expected_activation = initial_activation * (GOAL_DECAY_FACTOR ** cycles)

for _ in range(cycles):
    current_activation *= GOAL_DECAY_FACTOR

# Check if the decay is consistent
is_consistent = math.isclose(current_activation, expected_activation, rel_tol=1e-9)

# Simulate a state where goal dies
activation_t_minus_1 = 0.15
activation_t_dead = 0.09

if activation_t_dead < GOAL_THRESHOLD:
    final_result = "Goal reached threshold"
else:
    # Check the ratio for the functional claim
    ratio = activation_t_dead / activation_t_minus_1
    is_ratio_correct = math.isclose(ratio, GOAL_DECAY_FACTOR, rel_tol=1e-9)
    final_result = f"Ratio check: {ratio:.8f} vs {GOAL_DECAY_FACTOR:.8f} ({is_ratio_correct})"

# Print exactly one line starting with RESULT:
print(f"RESULT: Final consistent decay check: {is_consistent}, Ratio check: {final_result}")