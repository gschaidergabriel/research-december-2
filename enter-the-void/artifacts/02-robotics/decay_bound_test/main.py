def check_decay_bound(activation_t, goal_act, tau, decay_rate):
    activation_t_plus_1 = activation_t * decay_rate
    return activation_t_plus_1 >= tau

# Test case based on room#1872: initial activation ~0.197, tau=0.05, decay=0.85
activation_start = 0.196874404371875
tau_threshold = 0.05
decay_constant = 0.85

# Test 1: Successful bound check (as per room#1872 data)
assert check_decay_bound(activation_start, 1, tau_threshold, decay_constant) == True

# Test 2: Boundary case where decay approaches threshold from above
activation_boundary = tau_threshold / decay_constant + 0.001
assert check_decay_bound(activation_boundary, 1, tau_threshold, decay_constant) == True

# Test 3: Failure case where decay falls below threshold (e.g., low initial activation)
activation_failure = tau_threshold / decay_constant - 0.001
assert check_decay_bound(activation_failure, 1, tau_threshold, decay_constant) == False

print("DECAY_BOUND_ASSERTIONS_PASSED")