import math
import random

random.seed(42)

def calculate_h_norm(state_dim, num_states=10):
    # Toy H_norm calculation: assume uniform prior for M and R_0
    H_M = math.log2(num_states) / math.log2(num_states) # Normalized is 1 if K=K
    # Simplified: H_norm proportional to 1/state_dim for small states
    return 1.0 / (state_dim + 1)

def run_simulation(R0_dim, M_dim, eta=0.01, T=10):
    H_norm_M = calculate_h_norm(M_dim)
    
    # Check H_InitialState
    H_norm_R0 = calculate_h_norm(R0_dim)
    initial_check = H_norm_R0 <= 0.1 * H_norm_M
    
    R_t_minus_1 = R0_dim
    for t in range(1, T + 1):
        # Check I_MinimalEntropy
        H_norm_Rt = calculate_h_norm(R0_dim + t) # State complexity increases
        invariant_check = H_norm_Rt <= 0.1 + eta * (1 - calculate_h_norm(R_t_minus_1))
        
        R_t_minus_1 = R0_dim + t
        if not invariant_check:
            return initial_check, False
            
    return initial_check, True

R0_dim = 32  # Example state dimension (from layout)
M_dim = 64  # Example possibility space dimension
initial_ok, invariant_ok = run_simulation(R0_dim, M_dim)
result_str = f"Initial body discovery bounds exploration variance: Initial={initial_ok}, Invariant={invariant_ok}"
print(f"RESULT: {result_str}")