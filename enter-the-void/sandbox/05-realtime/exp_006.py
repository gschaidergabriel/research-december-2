import random
random.seed(42)

# Toy parameters for risk evaluation
tau = 10.0
risk_values = [5.0, 12.0, 8.0] # Potential rho_alpha values for policies in Pi
# Policy selection: pi* is the argmin, but we test if the chosen minimum adheres to tau.

def select_best_policy(risks):
    # pi* is the argmin policy
    min_risk = min(risks)
    return min_risk

# Simulate the decision at time t
pi_star_risk = select_best_policy(risk_values)

# Check the invariant I_RiskConstraint: if pi* is the argmin, does it satisfy the bound?
is_invariant_held = pi_star_risk <= tau

# In this toy case, min(5, 12, 8) = 5, and 5 <= 10. The invariant holds.
RESULT: Risk-sensitive policy Invariant I_RiskConstraint held with pi*_risk=5.0