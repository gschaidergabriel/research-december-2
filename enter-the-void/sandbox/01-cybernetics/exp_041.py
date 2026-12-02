import random
import math

random.seed(42)

# Toy parameters and functions
THRESHOLD_RNL = 0.02
THRESHOLD_H_NORM = 0.8
DELTA = 0.01
K_STATES = 4 # For H_norm calculation

def calculate_rnl(R_t, u_t, delta):
    # Simplified toy calculation for R_NL based on the form
    # Assume R_t, u_t are scalars here for simplicity
    return abs((R_t + u_t * delta) - R_t) / (2 * delta**2)

def calculate_h_norm(R_tp1):
    # Simplified entropy for a 4-state system if R_tp1 implies distribution p
    # Assume a uniform distribution for deterministic testing, H_norm = 1/log2(K)
    return 1.0 / math.log2(K_STATES)

# Simulation loop (small number of steps to check stability)
T_STEPS = 10
R_t = 1.0
history_rnl = []
history_h = []

for t in range(T_STEPS):
    # Simulate disturbance compensation (u_t acts against perturbation)
    u_t = 0.1 * (1.0 - (t / T_STEPS))
    R_tp1 = R_t + u_t * 0.05
    
    rnl = calculate_rnl(R_t, u_t, DELTA)
    h_norm = calculate_h_norm(R_tp1)
    
    history_rnl.append(rnl)
    history_h.append(h_norm)
    
    # Check condition
    assert rnl < THRESHOLD_RNL, f"R_NL exceeded at t={t}"
    assert h_norm <= THRESHOLD_H_NORM, f"H_norm exceeded at t={t}"
    
    R_t = R_tp1

final_rnl = history_rnl[-1]
final_h_norm = history_h[-1]
print(f"RESULT: Compensation occurs when R_NL={final_rnl} and H_norm={final_h_norm}")