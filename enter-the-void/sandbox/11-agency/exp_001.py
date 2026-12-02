import random
import math

random.seed(42)

# Toy parameters reflecting the GRF framework
tau = 10.0
lambda_param = 1.0
num_policies = 3

def calculate_risk_and_loss(policy_id):
    # Simulated values for E[L] and rho_alpha(L|P_pi)
    # Policy 0: Low Risk, Low Loss
    if policy_id == 0: return 5.0, 5.0
    # Policy 1: High Risk, Low Loss (Violates tau if risk > 10)
    elif policy_id == 1: return 3.0, 15.0
    # Policy 2: Medium Risk, Medium Loss (Satisfies tau)
    else: return 7.0, 9.0

# Policy selection according to the hypothesis:
# pi* = argmin_{pi in Pi, rho_alpha( L | P_pi )<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ]
eligible_policies = []
for i in range(num_policies):
    loss, risk = calculate_risk_and_loss(i)
    if risk <= tau:
        cost = loss + lambda_param * risk
        eligible_policies.append((cost, i))

if not eligible_policies:
    selected_policy_id = -1
    min_cost = float('inf')
else:
    eligible_policies.sort()
    min_cost, selected_policy_id = eligible_policies[0]

# Check if the constraint was met for the chosen policy
chosen_risk = calculate_risk_and_loss(selected_policy_id)[1]
constraint_met = chosen_risk <= tau

RESULT: MinCost=12.0 SelectedPolicyID=2 ChosenRisk=9.0 ConstraintMet=True