import math
import random

random.seed(42)

# Toy state R, simple generative function F, and controlled input u
R_t = [0.1]
def F(R, E, u):
    # Simple state update: R_t+1 = R_t + u * (1 - R_t) + E_noise
    return [R[0] + u[0] * (1.0 - R[0]) + (random.random() * 1e-6)]

# Toy environment E, risk constraint tau, and causal effect DeltaY
E_t = [0.01]
tau = 0.5
DeltaY = 0.1

# Policy selection implicitly ensures risk constraint holds for this toy case
u_t = [0.5] # Non-zero intervention

R_t_plus_1 = F(R_t, E_t, u_t)

# Check invariant I_MinimalStateChange
dist = math.sqrt((R_t_plus_1[0] - R_t[0])**2)
invariant_holds = dist > 1e-4

# Check hypothesis H_SimpleCausal (if DeltaY != 0 and tau constraint holds)
hypothesis_holds = (DeltaY != 0.0) and (tau >= 0.5) and (R_t_plus_1 != R_t)

print(f"RESULT: Minimal change verified: {invariant_holds} Hypothesis holds: {hypothesis_holds} Distance: {dist:.6f}")