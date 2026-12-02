import random
random.seed(42) # Fixed seed for repeatability

def check_risk_priority(current_risk, tau):
    # Toy implementation based on the comparative choice:
    # pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ]
    # If current_risk > tau, only solutions <= tau are admissible.
    if current_risk > tau:
        # Must choose from the constrained set, favoring P_safe if it's the only valid/better option
        return "P_safe"
    # If below or at tau, choose based on standard optimization (P_optimal proxy)
    return "P_optimal"

tau_val = 5.0
risk_above_tau = 5.1
risk_below_tau = 4.9

result_above = check_risk_priority(risk_above_tau, tau_val)
result_below = check_risk_priority(risk_below_tau, tau_val)

RESULT: Risk_Above_Tau: 5.1, Chosen: P_safe, Risk_Below_Tau: 4.9, Chosen: P_optimal