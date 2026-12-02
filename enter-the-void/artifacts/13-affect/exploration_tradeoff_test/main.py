def check_exploration_threshold(novelty, rho_alpha_L_pi_factor):
    # Decay rate used is 0.85 based on daemon_mg reference
    return novelty > rho_alpha_L_pi_factor * 0.85

# Test Case 1: Exploration condition met (Novelty 0.95 > Risk*Decay 0.42)
novelty_1 = 0.95
risk_factor_1 = 0.42
assert check_exploration_threshold(novelty_1, risk_factor_1)

# Test Case 2: Exploration condition NOT met (Novelty 0.5 < Risk*Decay 0.7)
novelty_2 = 0.5
risk_factor_2 = 0.7
assert not check_exploration_threshold(novelty_2, risk_factor_2)

print("Exploration trade-off criteria validated")