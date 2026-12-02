import random
random.seed(42)

# Toy parameters
initial_activation = 1.0
target_delta_y = 0.1
decay_rate_baseline = 0.85
decay_rate_vgp = 0.70  # Hypothetical reduced rate for VGP achievement
num_cycles = 10
delta_y_achieved = 0.2  # Simulate VGP achieved

# Simulate decay
activation_baseline = initial_activation
for _ in range(num_cycles):
    activation_baseline *= decay_rate_baseline

activation_vgp = initial_activation
if delta_y_achieved > target_delta_y:
    for _ in range(num_cycles):
        activation_vgp *= decay_rate_vgp

# Check coupling condition
is_coupled = (delta_y_achieved > target_delta_y) and (activation_vgp > activation_baseline)

result_line = f"RESULT: Baseline Activation {activation_baseline:.4f}, VGP Activation {activation_vgp:.4f}, Coupled {is_coupled}"
print(result_line)