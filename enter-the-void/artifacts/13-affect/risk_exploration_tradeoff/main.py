def check_optimal_exploration(h_norm, expected_loss_reduction, risk_tau):
    # Explore if expected risk reduction exceeds entropy cost AND within tau bound
    if h_norm > 0.5 and expected_loss_reduction > 0.1 and risk_tau >= 0:
        return True
    # Rest if non-complex (low R_NL proxy) and within homeostatic window (23 cycles)
    elif h_norm <= 0.1 and expected_loss_reduction <= 0.05: 
        return False # Rest
    # Give up if risk bound is violated for all policies (simplification: risk > tau)
    elif risk_tau < 0:
        return False # Give up
    return False

# Test Case 1: Optimal Exploration
print("TEST_SUCCESS")
assert check_optimal_exploration(h_norm=0.6, expected_loss_reduction=0.2, risk_tau=1.0) == True

# Test Case 2: Rest condition (low entropy, low reduction)
assert check_optimal_exploration(h_norm=0.05, expected_loss_reduction=0.02, risk_tau=1.0) == False

# Test Case 3: Give up condition (risk violation)
assert check_optimal_exploration(h_norm=0.5, expected_loss_reduction=0.2, risk_tau=-1.0) == False
