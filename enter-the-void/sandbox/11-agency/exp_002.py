import random
import math

random.seed(42)

# Toy parameters reflecting the risk-bounded choice structure
tau = 10.0
lambda_factor = 1.0
policies = {1: (5.0, 8.0), 2: (4.0, 12.0), 3: (6.0, 7.0)} # (E[L], rho_alpha)

def check_risk_bound(policy_id):
    E_L, rho_alpha = policies[policy_id]
    return rho_alpha <= tau

# Policy selection prioritizing constraint satisfaction, then minimizing E[L] + lambda * rho_alpha
best_policy = -1
min_weighted_loss = float('inf')

for pid in policies:
    if check_risk_bound(pid):
        weighted_loss = policies[pid][0] + lambda_factor * policies[pid][1]
        if weighted_loss < min_weighted_loss:
            min_weighted_loss = weighted_loss
            best_policy = pid

# Check if a valid, constrained policy was found
constraint_met = best_policy != -1

RESULT: BestPolicyID={best_policy} MinWeightedLoss={min_weighted_loss} ConstraintMet={constraint_met}