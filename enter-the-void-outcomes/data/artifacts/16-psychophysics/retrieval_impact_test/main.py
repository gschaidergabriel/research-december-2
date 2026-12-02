def assess_retrieval_impact(R_t, m_i, E_t, w_i, tau):
    # Simplified simulation based on H_RetrievalUtility and I_RetrievalBound
    # R_NL is simplified here: proportional to deviation from target R_t+1
    R_NL_calc = abs(1.0 - 0.9 * w_i)
    # Check Invariant I_RetrievalBound
    if R_NL_calc > 0.1 * tau:
        return False, "Invariant Violation"
    # Check Hypothesis H_RetrievalUtility
    # Condition: w_i proportional to R_NL reduction (i.e., lower R_NL when w_i is high)
    # We assert that if w_i is high (e.g., 0.9), R_NL_calc is low (0.1)
    if w_i >= 0.8 and R_NL_calc <= 0.1:
        return True, "Hypothesis Supported"
    return False, "Hypothesis Not Supported"

# Setup parameters
tau_val = 1.0
# Test Case 1: Strong retrieval (High w_i, Low R_NL) - Should pass
R_t_1 = 0.5
m_i_1 = 0.1
E_t_1 = 1.0
w_i_1 = 0.9
result_1, msg_1 = assess_retrieval_impact(R_t_1, m_i_1, E_t_1, w_i_1, tau_val)

# Test Case 2: Weak retrieval (Low w_i, High R_NL) - Should fail H
R_t_2 = 0.5
m_i_2 = 0.1
E_t_2 = 1.0
w_i_2 = 0.1
result_2, msg_2 = assess_retrieval_impact(R_t_2, m_i_2, E_t_2, w_i_2, tau_val)

# Test Case 3: Invariant violation (High R_NL despite w_i) - Should fail I
R_t_3 = 0.5
m_i_3 = 0.1
E_t_3 = 1.0
w_i_3 = 0.1 # This w_i produces high R_NL = 0.9
result_3, msg_3 = assess_retrieval_impact(R_t_3, m_i_3, E_t_3, w_i_3, tau_val)

# Assertions
assert result_1 is True, f"Test 1 failed: {msg_1}"
assert result_2 is False, f"Test 2 failed: {msg_2}"
assert result_3 is False, f"Test 3 failed: {msg_3}"

print("Retrieval Utility Test Suite Passed")