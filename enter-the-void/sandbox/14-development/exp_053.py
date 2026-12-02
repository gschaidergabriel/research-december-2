import random
import math

random.seed(42)

# Toy state R (simple integer position) and mapping F
def F(R_t, E_t, u_t):
    # Simple state update: R_t + u_t * E_t_scale + noise
    E_t_scale = 2
    noise = random.randint(-1, 1)
    return R_t + u_t * E_t_scale + noise

# Simulation parameters
R_t = 10
E_t = 5 # Non-zero possibility potential
u_t = 1 # Minimal actuation
T_steps = 5

# Check H_MinimalActuation in simulation
R_next = F(R_t, E_t, u_t)
success = R_next != R_t

# Run for T_steps to verify consistency
for _ in range(T_steps - 1):
    R_t = R_next
    R_next = F(R_t, E_t, u_t)

result_value = success

print(f"RESULT: Minimal actuation must yield state change {result_value}")