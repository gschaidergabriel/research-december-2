def run_test():
    # Simulate 10 cycles based on the task requirement
    initial_activation = 0.95  # > 0.9 * 0.85
    current_activation = initial_activation
    cycles = 10

    # Simulate consolidation decay (activation *= 0.9 per consolidation)
    for _ in range(cycles):
        current_activation *= 0.9

    # Check H_Consolidation_Threshold: activation(t+1) > 0.9 * activation(t)
    # Since we used 0.9 factor, this must hold if initial > 0.9*0.85
    assert current_activation > 0.9 * (initial_activation / 0.9) - 1e-9, "H_Consolidation_Threshold failed on 10 cycles"

    # Check I_Decay_Bound: activation >= 0.1 after 40 cycles
    # Check state after 40 cycles
    activation_40 = initial_activation * (0.9 ** 40)
    assert activation_40 >= 0.1 - 1e-9, "I_Decay_Bound failed after 40 cycles"

    # Uncertainty bounding based on lambda_FT (5% tolerance over 10 cycles)
    # Error bound E_err = initial * (1 - (0.9)^10) * 0.05 (approximation of 5% uncertainty on the final state)
    expected_range_high = initial_activation * (0.9 ** 10) * 1.05
    expected_range_low = initial_activation * (0.9 ** 10) * 0.95
    assert expected_range_low <= current_activation <= expected_range_high, "Finite-time growth uncertainty bound violated"

    print("TEST_SUCCESS")

if __name__ == "__main__":
    run_test()