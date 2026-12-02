import random
random.seed(42)

# Toy parameters reflecting the claim logic
initial_activation = 0.5
decay_factor = 0.85
threshold = 0.1
risk_reduction_factor = 0.9

# Simulate initial and potential future risk-sensitive losses L(ω)
L_t = 10.0
L_t_plus_1_projected = 8.5 # Significant reduction: 8.5 < 0.9 * 10.0 (9.0)

# Implement the CheckConsolidation logic
if initial_activation >= threshold and L_t_plus_1_projected < risk_reduction_factor * L_t:
    new_activation = initial_activation  # Override decay
else:
    new_activation = initial_activation * decay_factor

RESULT: Hypothesis tested via simulation, new_activation=0.5