import random
import math

random.seed(42)

# Toy parameters reflecting the daemon equation and entropy target
baseline = 1.0
theta_decay = 0.97
u_force_strength = 0.2 # Hypothetical input strength
target_reduction = 0.1

# Toy state: [m_alt, m_neu, H_norm]
R_t = [0.8, 0.2, 0.5] 

def calculate_next_state(R_t, u_t):
    m_alt_t, m_neu_t, h_norm_t = R_t
    # Natural decay simulation
    m_neu_natural = theta_decay * m_alt_t + (1 - theta_decay) * baseline
    # Controlled input effect: u_t pushes m_neu towards baseline faster, reducing H_norm
    m_neu_forced = m_neu_natural - u_t * (h_norm_t - baseline) * 0.5 
    # Simulate state update (simplified)
    h_norm_t_plus_1 = max(0.0, h_norm_t - u_t * 0.3)
    return [m_alt_t, m_neu_forced, h_norm_t_plus_1]

# Test Case: u(t) applied to force entropy reduction
u_t = 1.0 # Maximum allowed controlled input in this toy model
R_t_plus_1 = calculate_next_state(R_t, u_t)

# Check invariant I_EntropyBoundCheck
h_norm_t_plus_1 = R_t_plus_1[2]
h_norm_t = R_t[2]
entropy_check = h_norm_t_plus_1 < h_norm_t - target_reduction

# Final result based on simulation
result_val = entropy_check

print(f"RESULT: {result_val} {h_norm_t_plus_1}")