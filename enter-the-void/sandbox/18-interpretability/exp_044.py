import random
def check_affect_risk(H_norm, rho_alpha, tau):
    return H_norm <= 0.6 or rho_alpha <= tau

# Setup fixed seed for determinism
random.seed(42)

# Define parameters based on hypothesis/evidence
tau = 0.05
# Simulate states: H_norm high, rho_alpha violating tau
H_norm_high = 0.7
rho_alpha_violation = 0.1

# Test case 1: H_norm > 0.6 AND rho_alpha > tau (Should fail invariant)
test1_result = check_affect_risk(H_norm_high, rho_alpha_violation, tau)

# Test case 2: H_norm <= 0.6 (Should pass regardless of rho_alpha)
test2_result = check_affect_risk(0.5, rho_alpha_violation, tau)

# Test case 3: rho_alpha <= tau (Should pass regardless of H_norm)
test3_result = check_affect_risk(H_norm_high, 0.02, tau)

# Determine outcome based on strict check of the hypothesis (H_Affect_Risk_Bounded)
# The hypothesis claims the invariant *must* hold for all t.
# Since Test 1 results in False, the hypothesis is falsified by this instance.
final_status = not test1_result

# Result format required
print(f"RESULT: Hypothesis tested with threshold tau={tau}, Test1_Pass={test1_result}, Final_Hypothesis_Status={final_status}")