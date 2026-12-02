import random
import math

random.seed(42)

# Parameters based on framework/claim
LAMBDA = 0.5
TAU = 1.0
NUM_ITER = 100

# Toy setup: Policies (P1=Exploit, P2=Explore)
# E_pi[L] and rho_alpha(L) for P1 and P2
L_P1 = 0.5; R_P1 = 0.2
L_P2 = 0.4; R_P2 = 0.8

# Check constraints and objective for each policy
valid_P1 = R_P1 <= TAU
valid_P2 = R_P2 <= TAU

# Calculate objective components
Obj_P1 = L_P1 + LAMBDA * R_P1
Obj_P2 = L_P2 + LAMBDA * R_P2

# Determine optimal policy pi* based on I_OptimalPolicy
if valid_P1 and valid_P2:
    pi_star = 1 if Obj_P1 <= Obj_P2 else 2
elif valid_P1:
    pi_star = 1
else:
    pi_star = 2 if valid_P2 else 0 # 0 means no admissible policy

# Check claim H_ExplorationTradeoff for transition P1->P2
# Delta E[L] = L_P2 - L_P1 = 0.4 - 0.5 = -0.1
# Delta rho_alpha(L) = R_P2 - R_P1 = 0.8 - 0.2 = 0.6
delta_L = L_P2 - L_P1
delta_R = R_P2 - R_P1
condition = delta_L < LAMBDA * delta_R

# Final result based on condition and optimality
result_str = "Exploration is warranted only when risk-adjusted expected loss decreases below the threshold imposed by tau" if condition else "Exploration is not warranted under current risk/loss parameters"

print(f"RESULT: {result_str} | Delta_L: {delta_L:.2f} | Lambda*Delta_R: {LAMBDA * delta_R:.2f} | Pi*: {pi_star}")