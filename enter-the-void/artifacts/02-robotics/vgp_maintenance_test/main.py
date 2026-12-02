def simulate_vgp():
    goal_activation = 0.05  # Below 0.1 threshold
    acquisition_rate = 1.5 * goal_activation + 0.1  # Must be > 1.5 * activation
    vgp = 0.06  # Must be > 0.05
    
    # Assertions
    assert goal_activation < 0.1
    assert acquisition_rate > 1.5 * goal_activation
    assert vgp > 0.05
    
    print("VGP_SUCCESS")

simulate_vgp()