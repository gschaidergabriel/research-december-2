import random
import math

random.seed(42)

def calculate_h_norm(state_val):
    # Toy H_norm simulation: simpler than actual Shannon entropy for fixed state
    return state_val / 10.0

def calculate_r_nl(state_val, input_val, delta):
    # Toy R_NL simulation based on magnitude difference
    return abs(state_val - (state_val + input_val) * delta)

# Setup for H_NL_ConsistentDelta check: H_norm > 0.6 must imply R_NL(..., 0.01) < 0.02
T_H = 0.6
T_R_NL = 0.02
D_CHECK = 0.01
R_NL_MAX_ALLOW = 0.02

# Simulate a state where H_norm exceeds 0.6
R_t_high_entropy = 7.0 # H_norm = 0.7 > 0.6
u_t_input = 1.5

# Check the core hypothesis condition: H_norm > 0.6 AND R_NL(..., 0.01) >= 0.02
h_norm = calculate_h_norm(R_t_high_entropy)
r_nl_check = calculate_r_nl(R_t_high_entropy, u_t_input, D_CHECK)

is_high_entropy = h_norm > T_H
hypothesis_holds = not (is_high_entropy and r_nl_check >= R_NL_MAX_ALLOW)

if hypothesis_holds:
    result_value = r_nl_check
else:
    result_value = r_nl_check + 0.1 # Indicate failure

RESULT: Measured R_NL under high entropy conditions: {result_value:.4f}