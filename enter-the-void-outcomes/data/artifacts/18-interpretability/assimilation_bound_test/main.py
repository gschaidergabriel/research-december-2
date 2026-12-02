def check_assimilation_bound(te_value):
    # Corresponds to I_LowInputTE: TE_i->j < 0.4
    return te_value < 0.4

# Test case 1: TE below threshold
assert check_assimilation_bound(0.39) == True
# Test case 2: TE exactly at threshold (should fail strict inequality)
assert check_assimilation_bound(0.4) == False
# Test case 3: TE above threshold
assert check_assimilation_bound(0.41) == False

print("H_AssimilationUnderConstraint_Test_Passed")