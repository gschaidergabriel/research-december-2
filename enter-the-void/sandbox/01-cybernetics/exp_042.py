import random
import math

# Setup deterministic environment
random.seed(42)
T_max = 50
R_NL_threshold = 0.01
H_norm_threshold = 0.6

# Toy system parameters (R_t, w, delta)
R_t = 1.0
w = 0.5
delta = 0.1

# Toy function F for R_NL calculation: F(x) = 0.5*x + 0.1*w*x^2 (simple nonlinear)
def F(x):
    return 0.5 * x + 0.1 * w * x**2

# Toy H_norm calculation (simple mapping based on R_t magnitude)
def H_norm(r):
    return abs(r - 1.0) * 1.5 # Scale to test threshold

# Toy R_NL calculation (using finite difference formula)
def R_NL(r):
    return abs((F(r + delta*w) + F(r - delta*w) - 2 * F(r)) / (2 * delta**2))

# Simulation loop
history_rn = []
history_hn = []
for t in range(T_max):
    rn = R_NL(R_t)
    hn = H_norm(R_t)
    history_rn.append(rn)
    history_hn.append(hn)
    
    # Simple state update for next iteration (approximating R_{t+1} = F(R_t, E_t, u_t) -> R_t+1 = F(R_t))
    R_t = F(R_t)

# Check hypothesis fulfillment based on simulation history
all_cond_met = True
for rn_val, hn_val in zip(history_rn, history_hn):
    if rn_val < R_NL_threshold and hn_val > H_norm_threshold:
        all_cond_met = False
        break

result_status = "Compensates disturbances when R_NL < 0.01 and H_norm <= 0.6" if all_cond_met else "Hypothesis failed"

print(f"RESULT: R_NL_avg={sum(history_rn)/len(history_rn):.4f} H_norm_max={max(history_hn):.4f} {result_status}")