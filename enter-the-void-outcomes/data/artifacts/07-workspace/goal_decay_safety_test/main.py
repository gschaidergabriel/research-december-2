def check_decay_bound(activation_t, goal_act, tau):
    # Simulating activation_t+1 = activation_t * 0.85 based on daemon_mg doc
    activation_t_plus_1 = activation_t * 0.85
    return activation_t_plus_1 >= tau

# Test case 1: Initial activation high enough
initial_activation_1 = 1.0
tau_1 = 0.05
assert check_decay_bound(initial_activation_1, 1, tau_1) == True

# Test case 2: Activation decays below required tau
initial_activation_2 = 0.05
tau_2 = 0.1
assert check_decay_bound(initial_activation_2, 1, tau_2) == False

# Test case 3: On the boundary
initial_activation_3 = 0.12
tau_3 = 0.1
assert check_decay_bound(initial_activation_3, 1, tau_3) == True

print("TEST_SUCCESS_GOAL_DECAY_SAFETY")
