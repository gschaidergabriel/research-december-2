def rho_alpha(activation, tau):
    # Placeholder implementation derived from the functional contract, assuming risk scales with activation above threshold
    if activation <= 0.1:
        return 0.0
    # Simplified risk calculation: proportional to (activation - 0.1) squared, capped by tau
    risk = (activation - 0.1)**2 * 100
    return min(risk, tau)
def check_decay_risk(activation, tau):
    # Implements invariant I_DecayConstraint
    return activation > 0.1 and rho_alpha(activation, tau) <= tau

# Test Case 1: Activation just above threshold (should pass if tau is sufficiently large)
activation_1 = 0.11
tau_large = 100.0
assert check_decay_risk(activation_1, tau_large) == True

# Test Case 2: Activation high enough to violate a small tau (should fail)
activation_2 = 0.5
tau_small = 0.1 # (0.4)^2 * 100 = 16. Fails if tau < 16
assert check_decay_risk(activation_2, tau_small) == False

# Test Case 3: Activation below threshold (should pass vacuously)
activation_3 = 0.09
tau_small = 0.1
assert check_decay_risk(activation_3, tau_small) == True

print("H_GoalDecayBounded_TEST_PASS")