import random
import math

random.seed(42)

# Toy parameters
N_obs = 100
T_final = 110
delta = 0.01
R_NL_threshold = 1e-4

# Simulate a simple system state R(t) that evolves with a fixed, simple non-linear function F
# R is 1D for simplicity in the residual check
def F(R, w):
    # Simple quadratic non-linearity: F(R) = R + w*R^2
    return R + w * R * R

# Initial model parameters (w_initial) and a capability change (w_final)
w_initial = 0.1
w_final = 0.2 # Change in physical capability/mapping

# Simulation loop: initial learning phase (w=w_initial)
R_t = 1.0
w = w_initial
history_R_t = [R_t]

for t in range(N_obs):
    R_t = F(R_t, w)
    history_R_t.append(R_t)

# Simulate the capability change mid-learning (simplification: jump after N_obs/2)
w = w_final

# Simulation loop: adaptation phase (w=w_final)
for t in range(N_obs, T_final):
    R_t = F(R_t, w)
    history_R_t.append(R_t)

# Calculate R_NL at the final state R_t using the functional form F
# R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
B = R_t
# Since F is explicitly quadratic, the finite-difference residual (for Q(w,w)) should be close to 0
# for the approximation to hold in this simplified case where the structure is known.
# We check the numerical residual against the threshold.
try:
    numerator = F(B + delta*w) + F(B - delta*w) - 2 * F(B)
    R_NL = abs(numerator) / (2 * delta**2)
except ZeroDivisionError:
    R_NL = float('inf')

assert R_NL < R_NL_threshold

print(f"RESULT: Final R_NL={R_NL}")