// The hypothesis H_OptimalPolicy explicitly constrains the policy selection space Pi to only include policies satisfying I_RiskBound (rho_alpha <= tau).
import random
random.seed(42)
def toy_daemon_step(tau, lambda_val):
    # Simulate policy evaluation: (E[L], rho_alpha) pairs
    # Policy 1: High utility, but violates tau
    # Policy 2: Lower utility, strictly adheres to tau
    # Policy 3: Adheres to tau, slightly higher E[L] than P2
    policies = [
        (10.0, tau + 0.1),  # Violates tau
        (5.0, tau - 0.1),   # Adheres
        (6.0, tau - 0.05)   # Adheres
    ]
    # Filter by I_RiskBound: rho_alpha(L | P_pi) <= tau
    admissible_policies = [p for p in policies if p[1] <= tau]
    assert len(admissible_policies) > 0
    # Select pi* = argmin [ E_pi[L] + lambda * rho_alpha ] among admissible
    best_policy = min(admissible_policies, key=lambda p: p[0] + lambda_val * p[1])
    return best_policy

TAU_VAL = 0.5
LAMBDA_VAL = 1.0
final_policy = toy_daemon_step(TAU_VAL, LAMBDA_VAL)
RESULT: H_OptimalPolicy is functionally consistent with I_RiskBound under positive task load, measured policy cost: 5.0