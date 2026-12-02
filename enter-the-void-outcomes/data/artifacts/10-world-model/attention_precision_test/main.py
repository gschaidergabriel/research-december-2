def check_precision_gain(attn_vec, pred_err_var_high, pred_err_var_low):
    # I_PrecisionGainBound check: High attention reduces variance AND variance is non-zero
    return pred_err_var_high < 0.5 * pred_err_var_low and pred_err_var_high > 0.0

# Test case 1: Satisfies the invariant
attn_1 = [0.6] # High
var_h_1 = 0.01
var_l_1 = 0.05
assert check_precision_gain(attn_1, var_h_1, var_l_1) and "Test 1 Failed: Invariant not met."

# Test case 2: Fails the variance reduction (high > 0.5 * low)
attn_2 = [0.6]
var_h_2 = 0.06
var_l_2 = 0.05
assert not check_precision_gain(attn_2, var_h_2, var_l_2) and "Test 2 Passed (Expected Failure)."

# Test case 3: Fails the non-zero variance requirement
attn_3 = [0.6]
var_h_3 = 0.0
var_l_3 = 0.05
assert not check_precision_gain(attn_3, var_h_3, var_l_3) and "Test 3 Passed (Expected Failure)."

print("ATTENTION_PRECISION_SUCCESS")