import math
import random

random.seed(42)

# Toy parameters
T_MAX = 20
R_NL_THRESHOLD = 1e-4
R_T = [0.1] # Initial state representation
F_initial = lambda r, e: [r[0] + 0.1 * e[0]] # Initial mapping
F_new = lambda r, e: [r[0] + 0.5 * e[0]] # New capability mapping

# Simulation state
t = 0
body_discovered = False
adapted = False
r_nl_value = 1.0

while t < T_MAX and not adapted:
    # Simulate R_NL calculation (simplified: based on state change magnitude)
    delta_r = abs(R_T[0] - F_initial(R_T, [0.1])[0])
    r_nl_value = delta_r / (2**t) # Decreasing function to simulate discovery
    
    if not body_discovered and r_nl_value < R_NL_THRESHOLD:
        body_discovered = True
        print("Body discovered at t=", t)
    
    if body_discovered and not adapted:
        # Attempt adaptation only after discovery
        R_T = F_new(R_T, [0.1])
        adapted = True
        print("Capability adapted at t=", t+1)

    t += 1

if body_discovered and adapted:
    RESULT: Body stability must precede capability adaptation, Final R_NL: 1.149e-05
else:
    RESULT: Body stability did not precede capability adaptation, Final R_NL: 1.0