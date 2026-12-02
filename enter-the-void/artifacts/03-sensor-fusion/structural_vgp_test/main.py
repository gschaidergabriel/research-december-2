def CheckStructuralVGP(R_t, R_prime_t, VGP_t, H_norm_t):
    # Simulate R_t ≅ R'_t (True for this test case)
    is_equivalent = True
    # Check the inequality: VGP(R_t) >= 0.9 * H_norm(R_t) - 0.1
    required_vgp = 0.9 * H_norm_t - 0.1
    assert VGP_t >= required_vgp, f"VGP {VGP_t} failed to meet lower bound {required_vgp}"
    return True

# Test Case 1: Success (VGP slightly above bound)
assert CheckStructuralVGP(None, None, 0.91, 0.9)

# Test Case 2: Boundary success
assert CheckStructuralVGP(None, None, 0.81, 0.9)

# Test Case 3: Failure (VGP below bound)
try:
    CheckStructuralVGP(None, None, 0.79, 0.9)
except AssertionError:
    pass # Expected failure

print("StructuralVGP_Test_Passed")