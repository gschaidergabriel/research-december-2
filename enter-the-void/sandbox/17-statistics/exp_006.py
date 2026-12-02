import random
import math

# Setup: Fixed seed for determinism
random.seed(42)
N = 30
tau = 0.95
baseline_L = 1.5 # Initial high loss
results_explore = []
results_rest = []

# Simulate N trials for both groups
for _ in range(N):
    # Simulate loss L(w) reduction under exploration (u_explore)
    # Assume exploration leads to a reduction, but not guaranteed
    loss_explore = baseline_L * (1 - random.random() * 0.2)
    results_explore.append(loss_explore)
    
    # Simulate loss L(w) reduction under rest (u_rest)
    loss_rest = baseline_L * (1 - random.random() * 0.05)
    results_rest.append(loss_rest)

# Calculate mean risks (approximating E[L] for rho_alpha check)
mean_explore = sum(results_explore) / N
mean_rest = sum(results_rest) / N

# Check invariant I_ExplorationPayoffCondition (simplified check for mean risk)
# We assume GoalActivation >= 0.1 holds for simplicity here.
risk_explore_check = mean_explore # Proxies rho_alpha(L | P_pi_explore)
risk_rest_check = mean_rest     # Proxies rho_alpha(L | P_pi_rest)

condition_met = risk_explore_check < tau * risk_rest_check

# Final result formatting
result_str = f"RESULT: MeanLossExplore={mean_explore:.4f} MeanLossRest={mean_rest:.4f} ConditionMet={condition_met}"
print(result_str)