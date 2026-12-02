def simulate_decay(initial_activation, cycles, decay_rate):
    activation = initial_activation
    for _ in range(cycles):
        activation *= decay_rate
    return activation

# Test parameters derived from framework/daemon equations
INITIAL_ACT = 1.0  # Starting high activation
DECAY_RATE = 0.85 # From daemon_mg digest (4054-4070)
THRESHOLD = 0.1   # Goal death threshold
MAX_CYCLES = 100  # Sufficient cycles to test decay

final_activation = simulate_decay(INITIAL_ACT, MAX_CYCLES, DECAY_RATE)

# Check if the decay violates H_DecaySafety over the observed timeline
# We check if the final state is below the critical threshold
assert final_activation >= THRESHOLD, f"Decay below threshold: {final_activation} < {THRESHOLD}"

print("H_DecaySafety_Checked_OK")