def R_NL(R_t, u_t, delta):
    # Simplified simulation of R_NL calculation
    return 0.01 if R_t > 5 else 0.05
def H_norm(R_tp1):
    # Simplified simulation of H_norm calculation
    return 0.7 if R_tp1 > 10 else 0.9
def check_feedback(R_t, u_t, R_tp1):
    # Corresponds to invariant I_ResolutionCheck
    return (R_NL(R_t, u_t, 0.01) < 0.02) and (H_norm(R_tp1) <= 0.8)

# Test case 1: Success condition met
R_t_pass = 6
u_t_pass = 1
R_tp1_pass = 11
assert check_feedback(R_t_pass, u_t_pass, R_tp1_pass) == True

# Test case 2: R_NL too high
R_t_fail_nl = 4
u_t_fail = 1
R_tp1_pass = 11
assert check_feedback(R_t_fail_nl, u_t_fail, R_tp1_pass) == False

# Test case 3: H_norm too high
R_t_pass = 6
u_t_pass = 1
R_tp1_fail = 9
assert check_feedback(R_t_pass, u_t_pass, R_tp1_fail) == False

print("AmbiguityResolved_t == True")