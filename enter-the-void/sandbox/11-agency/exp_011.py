import random
import math

random.seed(42)

# Toy parameters reflecting the risk-averse choice: pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ]
tau = 1.0
lambda_factor = 1.0
policies = [
    {'E_L': 0.5, 'rho_alpha': 0.8},  # Valid, low L
    {'E_L': 0.2, 'rho_alpha': 1.5},  # Invalid (rho > tau)
    {'E_L': 0.4, 'rho_alpha': 0.9}   # Valid, medium L
]

# Admissible set Pi: policies where rho_alpha <= tau
admissible_policies = [p for p in policies if p['rho_alpha'] <= tau]

# Check if the optimal choice minimizes L within the admissible set
best_policy = min(admissible_policies, key=lambda p: p['E_L'] + lambda_factor * p['rho_alpha'])

# Assertion: The selected best policy must belong to the admissible set
assert best_policy in admissible_policies

result_L = best_policy['E_L'] + lambda_factor * best_policy['rho_alpha']
print(f"RESULT: Optimal risk-constrained aggregate loss {result_L:.3f} for policy with E_L {best_policy['E_L']}")