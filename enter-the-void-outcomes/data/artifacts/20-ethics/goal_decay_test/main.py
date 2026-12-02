def regulate_goal_decay(activation, risk_bound, decay_rate):
    if risk_bound > 0.0: # Proxy for rho_alpha > tau
        return activation * decay_rate
    return activation

# Test setup: Goal activation > 0, Risk bound > 0 (violating tau)
initial_activation = 1.0
risk_exceeded = 0.1 # Proxy for rho_alpha > tau
expected_decay_rate = 0.8

# Test the invariant I_HighRiskDecay
new_activation = regulate_goal_decay(initial_activation, risk_exceeded, expected_decay_rate)

# Assert decay happens at specified rate (eta_g < 0.85)
assert new_activation == 0.8

# Test case: Risk not exceeded (should not decay according to implication)
no_risk_exceeded = 0.0
new_activation_no_risk = regulate_goal_decay(initial_activation, no_risk_exceeded, expected_decay_rate)
assert new_activation_no_risk == 1.0

print("GOAL_DECAY_TEST_SUCCESS")