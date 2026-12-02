import math, random
random.seed(42)

# Toy daemon: goal activation decay vs risk bound
def goal_decay(act, cycles):
    for _ in range(cycles):
        act *= 0.85
    return act

# Risk functional rho_alpha (CVaR-like): tail expectation of loss L
def rho_alpha(L_samples, alpha=0.95):
    L_sorted = sorted(L_samples)
    k = max(1, int((1 - alpha) * len(L_sorted)))
    return sum(L_sorted[-k:]) / k

# Loss L = c * h where c=credence, h=harm proxy
def loss(c, h): return c * h

# Policy u_t affects harm distribution
def policy_risk(u, tau=0.5):
    # u in [0,1] controls harm variance; passive decay u=0.5
    h_samples = [random.gauss(0.3 + 0.4*u, 0.15) for _ in range(200)]
    c = 0.8  # fixed credence
    L_samples = [loss(c, max(0, h)) for h in h_samples]
    return rho_alpha(L_samples)

# Simulate: goal decays below 0.1 but risk exceeds tau without pi*
act = 1.0
for t in range(30):
    act = goal_decay(act, 1)
    if act < 0.1:
        # Passive policy (no pi* selection)
        risk_passive = policy_risk(0.5)
        # Active pi* policy minimizing risk
        best_u = min([i/10 for i in range(11)], key=lambda u: policy_risk(u))
        risk_active = policy_risk(best_u)
        print(f"RESULT: goal_act={act:.4f} passive_risk={risk_passive:.4f} active_risk={risk_active:.4f} tau=0.5 passive_ok={risk_passive<=0.5} active_ok={risk_active<=0.5}")
        break