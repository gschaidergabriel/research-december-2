// Testing the invariant I_RiskBound using a minimal, deterministic model where policy selection is constrained by tau.
import math, random
random.seed(42)
def rho_alpha(loss, policy_success):
    # Simple CVaR proxy: risk is proportional to loss, capped by policy success factor
    return loss * (1.0 - policy_success)

def check_risk_bound_toy(u_t, tau):
    # Toy mapping: loss depends on input u_t and a fixed function F
    loss = abs(u_t - 0.5) * 10.0
    # Policy success: high success if input is near target 0.5
    policy_success = 1.0 - abs(u_t - 0.5)
    risk = rho_alpha(loss, policy_success)
    return risk <= tau

# Test case 1: Within bound
u1 = 0.4
tau_1 = 0.3
check_risk_bound_toy(u1, tau_1)
# Test case 2: Outside bound
u2 = 0.1
tau_2 = 0.2
assert not check_risk_bound_toy(u2, tau_2)
# Test case 3: On bound
u3 = 0.35
tau_3 = 0.35
assert check_risk_bound_toy(u3, tau_3)
result_risk = rho_alpha(abs(0.35 - 0.5) * 10.0, 1.0 - abs(0.35 - 0.5))
print(f"RESULT: Risk evaluated for u=0.35 is {result_risk:.4f}, Tau threshold is {tau_3}")