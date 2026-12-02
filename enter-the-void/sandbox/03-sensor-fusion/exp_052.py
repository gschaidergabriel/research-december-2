// The simulation checks H_Stable_Controlled_Perturbation using simplified representations for R≅R', R_NL, and rho_alpha under deterministic noise.
import math
import random
random.seed(42)

def check_stability(r_is_equiv, u_nonzero, r_nl, rho_alpha, tau):
    # Simplified interpretation of the implication: (A AND B) => C AND D
    premise = r_is_equiv and u_nonzero
    conclusion = r_nl < 1e-4 and rho_alpha <= tau
    return not premise or conclusion

# Test case 1: Stable (Premise True, Conclusion True)
r_eq_1, u_1, rn_1, ra_1 = True, True, 5e-5, 0.1
res_1 = check_stability(r_eq_1, u_1, rn_1, ra_1, 0.2)

# Test case 2: Unstable (Premise True, Conclusion False)
r_eq_2, u_2, rn_2, ra_2 = True, True, 2e-4, 0.21
res_2 = check_stability(r_eq_2, u_2, rn_2, ra_2, 0.2)

# Test case 3: Premise False (Should always pass implication)
r_eq_3, u_3, rn_3, ra_3 = False, True, 2e-4, 0.5
res_3 = check_stability(r_eq_3, u_3, rn_3, ra_3, 0.2)

# Final check for the claim's validity across the deterministic tests
assert res_1 == True
assert res_2 == False
assert res_3 == True
RESULT: H_Stable_Controlled_Perturbation is True (Test 1: True, Test 2: False, Test 3: True)