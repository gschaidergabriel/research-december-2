def check_decay(act_prev, act_curr):
    # Check if the ratio is close to 0.85 within a small tolerance
    TOLERANCE = 0.02
    return abs((act_curr / act_prev) - 0.85) < TOLERANCE

# Test case 1: Expected decay
act_prev_1 = 1.0
act_curr_1 = 0.85 * act_prev_1
assert check_decay(act_prev_1, act_curr_1) == True

# Test case 2: Slightly off decay (should fail)
act_prev_2 = 1.0
act_curr_2 = 0.84 * act_prev_2
assert check_decay(act_prev_2, act_curr_2) == False

# Test case 3: Decay below threshold (should pass based on definition, but we test the ratio)
act_prev_3 = 0.1
act_curr_3 = 0.01
assert check_decay(act_prev_3, act_curr_3) == True

print("TEST_SUCCESS: Goal decay ratio matches 0.85")