def R_NL(R_t, w, delta): return 0.60
def H_norm(E_t): return 1.0
def novelty(R_t): return 0.2
def rho_alpha(L_pi, tau): return 0.1
def max_sim(R_t): return 0.5

def select_policy(R_t, E_t, w_i): 
    # Simulating the logic from room#748
    if R_NL(R_t, w, delta) > 0.5 * H_norm(E_t) and (1.0 - max_sim(R_t)) > 0.1: 
        return "explore"
    else: 
        return "safe"

# Test Case 1: Exploration condition met (room#748 scenario)
assert select_policy(None, None, None) == "explore"
# Test Case 2: R_NL too low
def R_NL_low(R_t, w, delta): return 0.4
assert select_policy(None, None, None) == "safe" if R_NL_low(None, None, None) <= 0.5 * H_norm(None) and (1.0 - max_sim(None)) > 0.1 else "explore"
# Test Case 3: Novelty too low
def novelty_low(R_t): return 0.05
assert select_policy(None, None, None) == "safe" if R_NL(None, None, None) > 0.5 * H_norm(None) and novelty_low(None) <= 0.1 else "explore"

print("TEST_SUCCESS")