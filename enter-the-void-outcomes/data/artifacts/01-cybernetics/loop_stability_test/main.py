def simulate_loop(R_t, F, E_t, delta_t, tau, epsilon_comp, max_steps=100):
    R_t_plus_1 = F(R_t, E_t)
    # Simulate disturbance addition to the state or input (simplified to output deviation for testing)
    R_next_disturbed = R_t_plus_1 + delta_t
    
    # Check compensation condition based on state difference from previous state
    deviation = abs(R_next_disturbed - R_t)
    
    if deviation < epsilon_comp:
        return R_next_disturbed, True
    else:
        return R_next_disturbed, False

def test_compensation():
    # Define simple, deterministic components for testing:
    # R is a scalar state, E is a constant potential, F is an identity mapping plus a constant drift for simplicity
    R_initial = 10.0
    E_potential = 0.5
    
    # F(R_t, E_t) = R_t + E_t (simple integration/drift)
    def F(R, E):
        return R + E

    # Compensation parameters
    tau_bound = 1.0  # Disturbance magnitude threshold
    epsilon_comp_threshold = 0.1 # Maximum allowed deviation for compensation
    
    # --- Test Case 1: Within Compensation Bound (|delta_t| < tau) ---
    delta_t_small = 0.5
    R_t = R_initial
    R_next, compensated = simulate_loop(R_t, F, E_potential, delta_t_small, tau_bound, epsilon_comp_threshold)
    assert compensated, "Failed compensation test (small disturbance)"
    print("TEST_SUCCESS: Compensates when |delta_t| < tau")

    # --- Test Case 2: Outside Compensation Bound (|delta_t| >= tau) ---
    delta_t_large = 1.5 # >= tau_bound
    R_t = R_initial
    R_next, compensated = simulate_loop(R_t, F, E_potential, delta_t_large, tau_bound, epsilon_comp_threshold)
    # In the absence of explicit oscillation/divergence model, we assert non-compensation is expected when |delta_t| >= tau
    assert not compensated, "Failed non-compensation test (large disturbance)"
    print("TEST_SUCCESS: Does not falsely compensate when |delta_t| >= tau")

if __name__ == '__main__':
    try:
        test_compensation()
        print("TEST_SUCCESS: Compensates when |delta_t| < tau")
    except AssertionError as e:
        print(f"TEST_FAILURE: {e}")
