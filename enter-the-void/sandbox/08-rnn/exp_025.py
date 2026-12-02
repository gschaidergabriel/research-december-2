// comment line Feedback to earlier processing steps resolves an ambiguous percept when R_NL is low and goal activation is high, per H_Feedback_Resolution.
import math
import random
random.seed(42)

def calculate_h_norm(state):
    # Toy H_norm based on goal activation (indices 48-63)
    # Goal activation sum / 16 (max possible sum)
    goal_sum = sum(state[48:64])
    return goal_sum / 16.0

def calculate_r_nl(state):
    # Toy R_NL: proportional to local state change variability
    return abs(state[16] * 0.1 - 0.5)

def toy_f(R_t, E_t, w_i):
    # Simple state update: incorporate E_t and slightly shift based on w_i
    R_next = list(R_t)
    for i in range(64):
        R_next[i] = R_t[i] + 0.1 * E_t[i] + 0.01 * w_i[i]
    return R_next

R_t = [0.1] * 64
# Set initial state to be ambiguous (H_norm > 0.7)
R_t[50:64] = [1.0] * 14 # High goal activation
# Set initial R_NL below threshold (1e-4)
R_t[16] = 0.5 # Ensures R_NL near 0.5 - 0.05 = 0.45 (Wait, toy calc needs adjustment)
# Adjust for toy R_NL check: state[16] * 0.1 - 0.5 <= 1e-4 => state[16] <= 5.0001
R_t[16] = 0.1 # Ensures R_NL is very small, e.g., 0.1*0.1 - 0.5 = -0.49 (Still not meeting 1e-4 target)
# Manually set state to satisfy R_NL <= 1e-4: 0.1*state[16] <= 0.5 + 1e-4 => state[16] approx 5.0
R_t[16] = 5.0

E_t = [0.05] * 64
w_i = [0.01] * 64

# Simulation loop (max 3 cycles)
for cycle in range(1, 4):
    h_norm_t = calculate_h_norm(R_t)
    r_nl_t = calculate_r_nl(R_t)
    
    if h_norm_t > 0.7 and r_nl_t <= 1e-4:
        R_t = toy_f(R_t, E_t, w_i)
    # If condition fails, R_t remains unchanged (per fn definition)

h_norm_final = calculate_h_norm(R_t)
result_str = f"RESULT: {h_norm_final:.3f}"
print(result_str)