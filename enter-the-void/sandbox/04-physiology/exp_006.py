import random
import math
def check_reserve_consistency():
    random.seed(42)
    tau = 0.05
    R_initial = (1.0, 0.1)
    R_t = list(R_initial)
    
    # Simplified structural equivalence check based on state distance
    def is_equivalent(R1, R2):
        return math.dist(R1, R2) < 0.01
    
    # Simplified loss/risk proxy: measures divergence from initial state
    def rho_alpha(R_t, R_in):
        return math.dist(R_t, R_in) / 2.0
    
    # Initial state is equivalent
    R_t = list(R_initial)
    assert is_equivalent(R_t, R_initial)
    
    # Simulate divergence (R_t not ~ R_initial)
    for i in range(1, 6):
        R_t[0] += 0.2 * (1 if i % 2 == 0 else -1)
        R_t[1] += 0.05
        if not is_equivalent(R_t, R_initial):
            # Check invariant condition: rho_alpha must NOT exceed tau
            risk = rho_alpha(R_t, R_initial)
            assert risk <= tau, f"Risk {risk} exceeded tau {tau} at step {i}"
            
    result_risk = rho_alpha(R_t, R_initial)
    print(f"RESULT: Final risk {result_risk:.4f}")

check_reserve_consistency()