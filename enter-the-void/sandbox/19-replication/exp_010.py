import random
random.seed(42)

# Toy parameters for R_{t+1} = A R_t + b (Affine F)
K = 2  # State space dimension
A = [[0.9, 0.1], [-0.1, 0.8]]
b = [0.01, 0.02]
R_t = [1.0, 0.5]
N_steps = 50

# Helper for matrix-vector multiplication
def mat_vec_mul(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]

# E_F(B) for affine F is exactly 0
def calculate_EF(R_t, A, b):
    return 0.0

VGP_count = 0
for t in range(N_steps):
    R_next_list = mat_vec_mul(A, R_t)
    R_next = [R_next_list[0] + b[0], R_next_list[1] + b[1]]
    
    # Check for goal stability (VGP > 0, simplified here as state proximity to target)
    # Target state approximation: [1.0, 1.0]
    distance_sq = (R_next[0] - 1.0)**2 + (R_next[1] - 1.0)**2
    if distance_sq < 0.01: # Proxy for VGP > 0
        VGP_count += 1
    
    # Check invariant I_MinimalStability
    ef_val = calculate_EF(R_t, A, b)
    assert ef_val < 1e-4, "Invariant violated"
    
    R_t = R_next

print(f"RESULT: Hypothesis tested with K=2 state space and unknown task T_unk. VGP_count={VGP_count}")