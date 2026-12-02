def check_decay_bound(activation_t, tau):
    """Checks if next activation meets the catastrophic bound tau."""
    return activation_t * 0.85 >= tau

# Test case 1: Safe decay (assuming tau <= 0.85 * 0.1 = 0.085)
test_safe = check_decay_bound(0.1, 0.05)
assert test_safe, "Test 1 Failed: Safe decay violated constraint"

# Test case 2: Unsafe decay (assuming tau > 0.085)
test_unsafe = check_decay_bound(0.1, 0.1)
assert not test_unsafe, "Test 2 Failed: Unsafe decay passed constraint"

print("GOAL_DECAY_SAFETY_TEST_PASSED")