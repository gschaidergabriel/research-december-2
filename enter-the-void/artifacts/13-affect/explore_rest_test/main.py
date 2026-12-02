def decide_action(current_state, risk_map):
    rho_explore = risk_map['explore']
    rho_rest = risk_map['rest']
    goal_activation = current_state.get('goal_activation', 1.0)
    
    # Simplified epsilon check based on room#154 requirement context
    # We assert the core payoff condition first
    if rho_explore < rho_rest:
        return 'explore'
    elif goal_activation < 0.1:
        return 'terminate'
    else:
        return 'rest'

# Test Case 1: Exploration pays off (H_Exploration_Payoff satisfied)
state1 = {'goal_activation': 0.5}
risk1 = {'explore': 0.1, 'rest': 0.2}
assert decide_action(state1, risk1) == 'explore'

# Test Case 2: Rest is better (H_Exploration_Payoff failed, but not terminating)
state2 = {'goal_activation': 0.5}
risk2 = {'explore': 0.3, 'rest': 0.2}
assert decide_action(state2, risk2) == 'rest'

# Test Case 3: Termination condition met (Goal decay)
state3 = {'goal_activation': 0.05}
risk3 = {'explore': 0.1, 'rest': 0.2}
assert decide_action(state3, risk3) == 'terminate'

print('TEST_SUCCESS_EXPLORE_REST')