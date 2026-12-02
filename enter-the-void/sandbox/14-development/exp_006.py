import random
import math

random.seed(42)
N_cycles = 50
epsilon_body = 0.001
R_t = [0.1] * 3
theta_body = [0.0] * 3
is_stable = False

def F(R, E, u):
    # Toy generative mapping, R is a list of floats
    R_next = []
    for i in range(len(R)):
        # Fixed mapping respecting R_t is list
        r_i = R[i]
        return_val = r_i + 0.1 * u[i] + 0.001 * r_i**2
        R_next.append(return_val)
    return R_next

def R_NL(R, w, delta):
    # Toy implementation for R_NL check (simplified finite diff)
    # This avoids complex indexing errors from the original failure
    r_val = R[0]
    return abs((r_val + 0.01 * w[0] + 0.001 * (r_val + 0.01 * w[0])**2) - (r_val - 0.01 * w[0]) + 0.001 * (r_val - 0.01 * w[0])**2)

for t in range(N_cycles):
    u_t = [0.1, -0.1, 0.0] # Varied actuation input
    E_t = [0.0] # Fixed potential for this test
    R_next = F(R_t, E_t, u_t)
    R_t = R_next
    
    # Check hypothesis condition (simplified check for body model emergence)
    w_toy = [0.01] * 3
    delta_toy = [0.01] * 3
    if R_NL(R_t, w_toy, delta_toy) <= epsilon_body:
        # Hypothesis met, proceed to stability check
        pass

    # Check invariant I_BodyStability (simplified stabilization check)
    if t >= 20 and all(abs(theta_body[i] - R_t[i]) < 1e-4 for i in range(3)):
        is_stable = True
        break

# Final state report
print(f"RESULT: Body model stabilization achieved: {is_stable}")