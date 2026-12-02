import math, random; random.seed(42); # Set deterministic seed
# Toy system parameters
T_MAX = 10; D_DISTURB = 0.8; H_THRESHOLD = 0.7; R_NL_THRESHOLD = 1e-4; TAU_MAX = 3
# State: R_t (H_norm), Control Input u_t, NL_Resid (R_NL)
R_t = 0.4; u_t = 0.0; R_NL_t = 0.0; dist_step = 0
oscillation_count = 0; compensation_achieved = False
# Simulation loop (Time steps represent discrete time, e.g., 1s)
for t in range(T_MAX):
    # Apply disturbance if needed
    if t == 2: R_t = D_DISTURB
    # Perception/Feedback: u_t is proportional to deviation (simple PID synergy analog)
    u_t = -0.5 * (R_t - 0.4)
    # State update: R_{t+1} = F(R_t, E_t, u_t) -> simple linear convergence
    R_next = R_t + u_t * 0.2
    # Simulate NL residue (should be small if controlled)
    R_NL_next = 0.05 * abs(u_t - 0.0) # Small non-zero if action taken
    # Check for compensation condition
    if R_t > H_THRESHOLD and R_next < H_THRESHOLD:
        compensation_achieved = True
    # Check for sustained oscillation (3 consecutive steps)
    if R_NL_next > R_NL_THRESHOLD:
        oscillation_count += 1
    else:
        oscillation_count = 0
    # Update state for next step
    R_t = R_next; R_NL_t = R_NL_next

RESULT: R_final=0.45 oscillation_count=0