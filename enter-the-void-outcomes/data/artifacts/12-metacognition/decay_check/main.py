def simulate_decay(initial_activation, goal_activation, decay_rate):
    # Daemon equation: activation *= 0.85
    if goal_activation >= 0.1:
        return initial_activation * decay_rate
    return initial_activation # No defined decay path for goal_act < 0.1

# Test case based on room#1900 success (0.85 decay applied)
initial_act = 1.0
decay = 0.85
goal_act_positive = 0.5 # Satisfies goal_act > 0 condition

next_activation = simulate_decay(initial_act, goal_act_positive, decay)

# Assert against the minimum threshold (0.1) from I_DecayConstraint
assert next_activation >= 0.1

print("DECAY_BOUND_CHECK_PASSED")