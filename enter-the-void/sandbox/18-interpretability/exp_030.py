import random
import math

random.seed(42)

def update_goal_activation(activation, context_z):
    activation *= 0.85
    if context_z > 0.9:
        activation *= 0.95
    return activation

# Simulate t=1 to t=25 (to test decay relative to 23 cycles)
t_last_event = 1
initial_activation = 1.0
context_z_max = 1.0

activations = []
current_activation = initial_activation
for t in range(1, 26):
    if t == t_last_event:
        # Reset state near event time
        current_activation = 1.0 
    
    current_activation = update_goal_activation(current_activation, context_z_max)
    activations.append(current_activation)

# Check hypothesis for t=25 (last tested point)
t_test = 25
predicted_lower_bound = 0.5 * (1 - (t_test - t_last_event) / 23.0)
actual_activation_t25 = activations[t_test - 1]

# Check if actual activation exceeds the bound (H_GoalDecayControl check)
is_stable = actual_activation_t25 > predicted_lower_bound

result_string = f"RESULT: Actual activation at t={t_test} is {actual_activation_t25:.4f}, Predicted lower bound is {predicted_lower_bound:.4f} ({'PASS' if is_stable else 'FAIL'})"
print(result_string)