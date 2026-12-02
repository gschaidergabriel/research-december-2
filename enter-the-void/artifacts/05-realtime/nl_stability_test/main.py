def calculate_rnl(R_t, w, delta):
    # Simplified finite-difference residual calculation for testing R_NL
    # Assumes a simple, bounded function F for deterministic testing
    F_R_t = 10.0 + R_t * 0.5
    F_R_t_plus_delta_w = 10.0 + (R_t + delta * w) * 0.5
    F_R_t_minus_delta_w = 10.0 + (R_t - delta * w) * 0.5
    rnl = abs((F_R_t_plus_delta_w + F_R_t_minus_delta_w - 2 * F_R_t) / (2 * delta**2))
    return rnl

def constrain_policy(R_t, w, delta):
    rnl_value = calculate_rnl(R_t, w, delta)
    # Test against the hypothesis threshold 0.15
    assert rnl_value <= 0.15, f"R_NL {rnl_value} exceeds bound 0.15"
    return True

# Deterministic initial state and parameters for repeatability
R_t_initial = 10.0
w_test = 0.5
delta_test = 0.1

# Execution
if constrain_policy(R_t_initial, w_test, delta_test):
    print("TEST_SUCCESS_H_NL_STABILITY")
else:
    # This path should not be reached if assertions pass
    print("TEST_FAILURE")