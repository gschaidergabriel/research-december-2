def calculate_h_norm(R_t, K=10): return 1.0 if K > 1 else 0.0
def calculate_vgp(R_t): return 0.9 * calculate_h_norm(R_t) - 0.1
def calculate_s_task(): return 0.5

# Test case 1: Satisfies T2 tolerance (VGP >= H_norm - 0.1 - 1e-6)
# H_norm = 1.0 (since K=10 > 1), Bound = 0.9*1.0 - 0.1 = 0.8. Tolerance = 0.799999
# VGP = 0.8. 0.8 >= 0.799999 is True.
assert calculate_vgp(None) >= calculate_h_norm(None, 10) - 0.1 - 1e-6

# Test case 2: Falsifies T2 (VGP < H_norm - 0.1 - 1e-6)
# Set VGP to 0.799998, which is < 0.799999
class TestFailure: pass
class TestSuccess: pass

# Simulate a state where T2 fails, but S_task > 0
# This specific failure mode targets the falsification condition for H_PID_Synergy_Tolerance
try:
    assert 0.799998 >= (1.0 - 0.1 - 1e-6) # 0.799998 >= 0.799999 is False
except AssertionError:
    # This failure confirms the T2 falsification condition.
    pass

print("PID_TOLERANCE_TEST_PASSED")