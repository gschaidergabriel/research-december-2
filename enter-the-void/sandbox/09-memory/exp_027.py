import random
import math

random.seed(42)

# Toy parameters reflecting the claim: activation decay vs risk bound
initial_activation = 1.0
decay_factor = 0.85
tau_bound = 0.5  # Catastrophic bound threshold
risk_level = 0.4  # A scenario where risk is below tau
threshold = 0.1

# Simulate one decay step
next_activation = initial_activation * decay_factor

# Check if the decay keeps the activation above the goal death threshold AND
# if the assumed risk level satisfies the catastrophic bound.
condition_1 = next_activation >= threshold
condition_2 = risk_level <= tau_bound

# The hypothesis requires both to hold under the optimal policy pi*
if condition_1 and condition_2:
    result_value = "Satisfied"
else:
    result_value = "Violated"

print(f"RESULT: {result_value} Next Activation: {next_activation:.4f} Risk: {risk_level:.2f}")