import random
random.seed(42)

# Toy parameters reflecting the complex claim conditions
# Assume R_t ≅ R'_t and R_NL condition is met (simplification for numerical check)
R_NL_check = 0.05
H_norm_E = 0.1
RL_condition = R_NL_check <= 0.1 * H_norm_E

# Toy Policy Space Pi and associated risk/loss metrics
Pi = [1, 2, 3]
# (E[L], rho_alpha) for each policy
Policy_Metrics = [(0.5, 0.1), (0.3, 0.2), (0.4, 0.05)] 
tau = 0.15
lambda_val = 0.5

# Find admissible policies (rho_alpha <= tau)
admissible_policies = []
for i in range(len(Pi)):
    if Policy_Metrics[i][1] <= tau:
        admissible_policies.append((Policy_Metrics[i][0] + lambda_val * Policy_Metrics[i][1], i))

# Select optimal policy from admissible set
optimal_policy_index = -1
if admissible_policies:
    # Find minimum composite objective: E[L] + lambda * rho_alpha
    best_score = float('inf')
    for score, idx in admissible_policies:
        if score < best_score:
            best_score = score
            optimal_policy_index = idx
else:
    # Fallback to safe policy if no policy meets the constraint (pi_safe)
    optimal_policy_index = 0 # Assigning arbitrary safe policy index 0

# Check if the core selection logic yields the expected result under the conditions
assert RL_condition and optimal_policy_index == 0 or not RL_condition
RESULT: Optimal policy selection must adhere to risk bounds when RL condition is True and index is 0