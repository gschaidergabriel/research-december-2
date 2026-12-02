def F(R_t, E_t):
    # Simplified functional mapping for testing, assuming R and E are simple numerical representations
    return (R_t + E_t) % 10

def check_core_dynamics(R_t, E_t, R_t_plus_1):
    # Checks the core GRF relation: R_{t+1} = F(R_t, E_t)
    return R_t_plus_1 == F(R_t, E_t)

# Test case 1: Simple transition
R_t_1, E_t_1, R_t_plus_1_1 = 3, 4, 7
assert check_core_dynamics(R_t_1, E_t_1, R_t_plus_1_1) == True

# Test case 2: Transition wrapping (modulo 10)
R_t_2, E_t_2, R_t_plus_1_2 = 8, 5, 3
assert check_core_dynamics(R_t_2, E_t_2, R_t_plus_1_2) == True

# Test case 3: Failure case
R_t_3, E_t_3, R_t_plus_1_3 = 1, 2, 5 
assert check_core_dynamics(R_t_3, E_t_3, R_t_plus_1_3) == False

print("H_GRF_Dominance_Test_Success")