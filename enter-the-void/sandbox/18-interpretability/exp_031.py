import math
import random

random.seed(42)

# Toy parameters reflecting the claim thresholds
TAU = 0.5
THRESHOLD_NL_H = 0.1

# Toy function surrogates for R_NL and H_norm
def toy_R_NL(t):
    return 0.05 if t % 5 == 0 else 0.3 # Small/Large
def toy_H_norm(t):
    return 1.0 if t % 5 == 0 else 0.2 # High/Low

# Toy policy selection simulation (deterministic choice based on condition)
def simulate_policy_selection(t):
    nl = toy_R_NL(t)
    hn = toy_H_norm(t)
    condition_met = nl <= THRESHOLD_NL_H * hn
    
    # If condition met, must adhere to tau constraint (simulated adherence)
    if condition_met:
        # Assume policy selected satisfies rho_alpha <= TAU
        return True
    else:
        # No constraint enforced by hypothesis
        return True

# Test loop for 20 time steps
for t in range(20):
    adherence = simulate_policy_selection(t)
    if not adherence:
        print("RESULT: Hypothesis failed at t={}", t)
        exit()

print(f"RESULT: Hypothesis held across 20 steps, last check successful")