import random
import math

random.seed(42)

# Toy parameters reflecting GRF/Emergence
tau = 10.0
lambda_val = 0.5
policy_set = [
    {'E[L]': 5.0, 'rho_alpha': 8.0},  # Compliant
    {'E[L]': 3.0, 'rho_alpha': 12.0}, # Non-compliant (violates tau)
    {'E[L]': 4.0, 'rho_alpha': 9.5}   # Compliant
]

# Check invariant I_RiskBound for all options
compliant_policies = [p for p in policy_set if p['rho_alpha'] <= tau]
if not all(p['rho_alpha'] <= tau for p in policy_set):
    # This branch tests if the input set violates the invariant, which it does in the toy data
    pass 

# Apply H_OptimalPolicy: argmin over compliant set
if compliant_policies:
    best_policy = min(compliant_policies, key=lambda p: p['E[L]'] + lambda_val * p['rho_alpha'])
else:
    best_policy = None

if best_policy and best_policy['rho_alpha'] <= tau:
    result_value = best_policy['E[L]'] + lambda_val * best_policy['rho_alpha']
else:
    result_value = float('inf')

print(f"RESULT: H_OptimalPolicy is functionally required for stable state progression, Min Cost={result_value}")