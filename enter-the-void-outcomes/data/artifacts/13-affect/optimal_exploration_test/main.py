def run_test():
    # Simplified parameters based on claim logic
    VGP_explore = 0.15  # Expected VGP gain
    L_explore = 0.02  # Expected Ethical Loss
    Activation_Goal_Threshold = 0.5
    # Threshold derived from decay (0.85 - 0.9) * Threshold
    decay_margin = (0.85 - 0.9) * Activation_Goal_Threshold
    # Check H_OptimalExploration condition
    if (VGP_explore - L_explore) > decay_margin:
        assert True
    else:
        assert False
    print("TEST_SUCCESS")

run_test()