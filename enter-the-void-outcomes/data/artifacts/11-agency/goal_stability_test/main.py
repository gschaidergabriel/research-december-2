def check_goal_stability(act_t, vgp_t):
    return (act_t < 0.1) ? (vgp_t > 0.5) : True

# Test Case 1: Activation low, VGP sufficient
assert check_goal_stability(0.05, 0.6) == True

# Test Case 2: Activation low, VGP insufficient (should fail)
assert check_goal_stability(0.05, 0.4) == False

# Test Case 3: Activation high (invariant should pass regardless of VGP)
assert check_goal_stability(0.5, 0.1) == True

# Test Case 4: Activation at boundary low (0.1) - should pass as per logic
assert check_goal_stability(0.1, 0.3) == True

print("GOAL_STABLE_VERIFIED")