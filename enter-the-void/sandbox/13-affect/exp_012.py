import random
import math

random.seed(42)

T_max = 100 / 2.0 # Using a toy value for lambda_FT
T_max = int(T_max)

def toy_rho(state_entropy_norm, action):
    # Toy risk: lower entropy means less uncertainty, higher risk if exploration fails
    if action == "explore":
        return max(0.01, 1.0 - state_entropy_norm - 0.1)
    else: # rest
        return max(0.01, 0.5 - state_entropy_norm * 0.5)

# Simplified simulation for T_max steps
current_norm = 0.8
epsilon_synergy = 0.05 # Toy value for S_task related epsilon

for t in range(T_max):
    rho_explore = toy_rho(current_norm, "explore")
    rho_rest = toy_rho(current_norm, "rest")

    # Checking the hypothesis condition for a single step
    if rho_explore < rho_rest:
        # Hypothesis H_Exploration_Payoff holds for this step
        pass
    elif abs(rho_explore - rho_rest) <= epsilon_synergy:
        # Invariant I_Exploration_Threshold holds for this step
        pass
    else:
        # Condition violated early, break
        break

    # Toy state evolution: exploration reduces norm faster
    if rho_explore < rho_rest:
        current_norm -= 0.05
    else:
        current_norm -= 0.01

    if current_norm < 0.05:
        current_norm = 0.05 # Clamp

# Final check based on the single step logic embedded in decide_action
final_rho_explore = toy_rho(current_norm, "explore")
final_rho_rest = toy_rho(current_norm, "rest")
action = "explore" if final_rho_explore < final_rho_rest else "rest"

print(f"RESULT: Action is {action} with rho_explore {final_rho_explore:.4f} and rho_rest {final_rho_rest:.4f}")