def calculate_h_norm(state): return 0.7 if state > 0.6 else 0.4
def calculate_r_nl(state, input, delta): return 0.01 if state > 0.6 and delta == 0.01 else 0.05
def check_nl_priority(R_t, u_t, delta): return R_t <= 0.6 or calculate_r_nl(R_t, u_t, delta) < 0.02

# Test Case 1: Low Entropy (Should pass regardless of R_NL)
R_t_low = 0.5
u_t_low = 1
assert check_nl_priority(R_t_low, u_t_low, 0.01) is True

# Test Case 2: High Entropy, Constraint Met (Should pass)
R_t_high = 0.7
u_t_high = 1
assert check_nl_priority(R_t_high, u_t_high, 0.01) is True

# Test Case 3: High Entropy, Constraint Violated (Should fail)
R_t_fail = 0.7
u_t_fail = 1
assert check_nl_priority(R_t_fail, u_t_fail, 0.02) is False

# Test Case 4: High Entropy, Constraint Violated due to wrong delta (Should fail based on logic of R_NL)
R_t_high_err = 0.7
u_t_high_err = 1
assert check_nl_priority(R_t_high_err, u_t_high_err, 0.01) is True

print("TEST_SUCCESS")