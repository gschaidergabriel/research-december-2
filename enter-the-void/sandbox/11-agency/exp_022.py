import random
import math

random.seed(42)

# Toy implementation: R_NL is simplified for numeric check based on the claim structure
def calculate_rnl(entropy, input_val, delta):
    # Simulated R_NL: proportional to entropy difference and inversely related to delta
    if entropy > 0.6:
        return (entropy - 0.6) * 100 / delta
    return 0.0

def check_hypothesis(entropy, input_val):
    # Test H_NL_ConsistentDelta: IF H_norm > 0.6 THEN R_NL(..., 0.01) < 0.02
    if entropy > 0.6:
        rnl_at_01 = calculate_rnl(entropy, input_val, 0.01)
        return rnl_at_01 < 0.02
    return True

# Test cases simulating high entropy
test_entropy_high = 0.7
test_entropy_low = 0.5
test_input = 1.0

# 1. Test case violating the spirit of the claim (to force failure or check boundary)
# A value that should fail the R_NL < 0.02 test at delta=0.01
# Requires (0.7 - 0.6) * 100 / 0.01 = 1000 > 0.02 (Clearly fails the premise)
# Since our toy function produces values > 0.02 for H>0.6, it should evaluate False.
result_high = check_hypothesis(test_entropy_high, test_input)

# 2. Test case below threshold
result_low = check_hypothesis(test_entropy_low, test_input)

# Assertions based on the *claim* structure (H_NL_ConsistentDelta must hold)
assert result_high == True, "High entropy condition failed the delta=0.01 check"
assert result_low == True, "Low entropy condition failed"

# Report based on the required format, ensuring correct string formatting
# We must confirm if the required condition holds for the specific case mentioned in EVIDENCE (delta=0.01)
# The check_hypothesis function already uses delta=0.01.
# The output must reflect the measured state consistency against the required boundary.
print("RESULT: Delta consistency required for H_NL_ConsistentDelta to be True")