import random
random.seed(42)

# Toy parameters
initial_activation = 1.0
memory_content = 0.5 # m_i
cycles = 10
uncertainty_threshold = 0.7

# Simulation loop
activation = initial_activation
for t in range(cycles):
    # Simulate E_t uncertainty for testing the invariant
    # Fixed deterministic sequence for testing the implication
    if t % 3 == 0:
        h_norm_et = 0.85 # > 0.7
    else:
        h_norm_et = 0.5 # <= 0.7

    # Apply invariant I_DecayConstraint
    if h_norm_et > uncertainty_threshold:
        # activation *= (1 - 0.9 * H_norm(E_t))
        activation *= (1 - 0.9 * h_norm_et)
    else:
        # activation *= 0.9
        activation *= 0.9

# Check if the decay was modulated (i.e., the factor was less than 0.9 when H>0.7)
decay_factor_at_high_uncertainty = (1 - 0.9 * 0.85)
decay_factor_at_low_uncertainty = 0.9

# Final state report
RESULT: Final activation %.4f; Modulation factor (H>0.7): %.4f
print(f"RESULT: Final activation {activation:.4f}; Modulation factor (H>0.7): {decay_factor_at_high_uncertainty:.4f}")