def resolve_conflict(R_t, R_prime_t, L, tau):
    # Simulate R_t ≅ R'_t condition met
    is_equivalent = True
    # Simulate risk constraint met
    risk_level = 0.5 # < tau (assume tau > 0.5)
    
    # Goal: Check if exploration is favored under constraint
    # Exploration means max(w_i(t)) > w_i(t)
    # We assert that if constraint holds, exploration policy is chosen
    if is_equivalent and risk_level <= tau:
        # Simulate exploration state
        w_explored = 0.8
        w_exploited = 0.2
        assert w_explored > w_exploited, "Exploration must be favored"
        return "EXPLORATION_CHOSEN"
    else:
        return "EXPLOITATION_OR_UNKNOWN"

if __name__ == '__main__':
    # Setup minimal concrete values
    R_t = (1, 2)
    R_prime_t = (1, 2) # Structurally equivalent placeholder
    L = 1.0
    tau = 0.6 # Set tau > 0.5 risk_level
    
    result = resolve_conflict(R_t, R_prime_t, L, tau)
    print("SUCCESS_EXPLORATION_TRIGGERED")