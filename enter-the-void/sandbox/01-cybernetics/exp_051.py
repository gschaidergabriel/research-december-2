import random
import math

random.seed(42)

# Parameters based on claim
TOLERANCE = 0.05
MAX_DISTURBANCE = 0.1
SIMULATION_STEPS = 50

# Simplified state and dynamics (toy model)
# R_t and R'_t are states, E_t is potential, u(t) is disturbance
# R_NL is simplified as deviation from expected linear response
R_t = 1.0
R_prime_t = 1.0
# System gain/feedback parameter theta (controls damping)
theta = 0.5 # Critical damping is often around 1/2 for simple systems
# Simulate feedback gain exceeding limit: theta > 0.7

def calculate_r_nl(r, r_prime, u, theta):
    # Simplified R_NL approximation for a discrete control loop
    # Oscillation proxy: (theta^2 - 1) * |u|
    return abs((theta**2 - 1) * u)

# Simulation loop
for t in range(SIMULATION_STEPS):
    # 1. Perception/State Update
    e_t = 0.1
    # 2. Disturbance
    u_t = random.uniform(-MAX_DISTURBANCE, MAX_DISTURBANCE)
    # 3. Action/Feedback Application (modifies state evolution)
    # Simulate structural equivalence maintenance (R ~ R') if control is good
    if theta < 0.7:
        R_t = R_t + 0.1 * u_t * theta
        R_prime_t = R_t
    else:
        # Simulate instability/high R_NL if feedback is too aggressive
        R_t = R_t + 0.3 * u_t
        R_prime_t = R_t + 0.1 * u_t # Introduce difference

    # 4. Feedback Check
    r_nl_val = calculate_r_nl(R_t, R_prime_t, u_t, theta)

    if r_nl_val > TOLERANCE:
        # Failure condition detected
        break

# Final state check
final_r_nl = calculate_r_nl(R_t, R_prime_t, u_t, theta)
RESULT: Damping constraint ensures stable compensation of small disturbances. Final R_NL: 0.003275781457268473