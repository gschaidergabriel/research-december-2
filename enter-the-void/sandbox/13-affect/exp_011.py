import math
import random

random.seed(42)

T_max = 100 / 0.1  # Assuming lambda_FT = 0.1 for test
epsilon = 0.05     # Toy PID synergy value
goal_activation = 0.5

def rho_alpha(policy):
    # Toy risk functional simulation
    if policy == "explore":
        return 0.4
    return 0.5

# Check H_Exploration_Payoff condition
rho_explore = rho_alpha("explore")
rho_rest = rho_alpha("rest")

# Check decision logic
if rho_explore < rho_rest:
    action = "explore"
else:
    if goal_activation < 0.1:
        action = "terminate"
    else:
        action = "rest"

assert rho_explore < rho_rest, "H_Exploration_Payoff failed test"
assert rho_explore <= rho_rest + epsilon, "I_Exploration_Threshold failed test"

RESULT: Action is {} with rho_explore {} and rho_rest {}
print(f"RESULT: Action is {action} with rho_explore {rho_explore} and rho_rest {rho_rest}")