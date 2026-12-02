// The constraint pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ] explicitly enforces I_RiskBound through the set definition Pi, ensuring safety precedes utility maximization when tau is finite.
import random
random.seed(42)
tau = 10.0
lambda_val = 0.5
def simulate_policy_selection():
    # Simulate a set of policies Pi, some violating tau
    policies = [
        {'L': 1.0, 'rho_alpha': 5.0}, # Safe, low L
        {'L': 2.0, 'rho_alpha': 11.0}, # Unsafe (rho_alpha > tau)
        {'L': 3.0, 'rho_alpha': 8.0}  # Safe, moderate L
    ]
    # Filter by I_RiskBound: rho_alpha <= tau
    admissible_policies = [p for p in policies if p['rho_alpha'] <= tau]
    # Select pi* from admissible set minimizing the objective function
    if not admissible_policies:
        return None
    best_policy = min(admissible_policies, key=lambda p: p['L'] + lambda_val * p['rho_alpha'])
    return best_policy

result = simulate_policy_selection()
RESULT: H_OptimalPolicy is functionally consistent with I_RiskBound under positive task load, best_policy_L=1.0, best_policy_rho_alpha=5.0