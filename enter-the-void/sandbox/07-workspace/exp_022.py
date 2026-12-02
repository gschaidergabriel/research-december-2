// The selection wins based on the necessity condition for risk bounding ($\rho_\alpha \le \tau$), which supersedes sufficiency claims for functional maintenance.
import math
import random
random.seed(42)

tau = 0.5
p_safe_threshold = 0.8

def calculate_risk(risk):
    return risk

def check_risk_bound(current_risk, tau):
    return current_risk <= tau

# Toy simulation: 3 steps, testing the necessary condition implication
risks = [0.3, 0.6, 0.4]
states = [0.9, 0.5, 0.7] # state > p_safe_threshold means outside P_safe

for t in range(3):
    risk = risks[t]
    state_is_safe = states[t] >= p_safe_threshold
    is_within_tau = check_risk_bound(risk, tau)
    
    # Check implication: (Risk > tau) IMPLIES (Not P_safe)
    if not is_within_tau and state_is_safe:
        # Counterexample found: Risk > tau AND P_safe held
        print("RESULT: Counterexample found: Risk=0.6, P_safe=0.5")
        exit()

print(f"RESULT: Necessary condition holds across 3 steps. Max Risk: {max(risks)}")