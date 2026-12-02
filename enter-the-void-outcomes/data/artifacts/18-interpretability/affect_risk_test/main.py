def check_affect_risk(H_norm, rho_alpha_val, tau):
    # I_Affect_Risk_Check: return H_norm <= 0.6 OR rho_alpha_val <= tau
    return H_norm <= 0.6 or rho_alpha_val <= tau

# Test case 1: H_norm <= 0.6 (should pass regardless of rho_alpha)
assert check_affect_risk(0.5, 0.9, 0.05) == True

# Test case 2: H_norm > 0.6 AND rho_alpha <= tau (should pass)
assert check_affect_risk(0.7, 0.04, 0.05) == True

# Test case 3: H_norm > 0.6 AND rho_alpha > tau (should fail, testing invariant violation)
assert check_affect_risk(0.7, 0.06, 0.05) == False

print("Affect Risk Invariant Satisfied")