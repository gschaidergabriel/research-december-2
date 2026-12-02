import math, random

random.seed(42)

def rho_alpha(L_samples, alpha=0.95):
    L_sorted = sorted(L_samples)
    idx = max(0, int(math.ceil(alpha * len(L_sorted))) - 1)
    return L_sorted[idx]

def check_risk_bound(goal_activation, tau=0.5):
    c = 0.3
    h = 1.0 - goal_activation
    L = c * h
    samples = [L * random.uniform(0.8, 1.2) for _ in range(100)]
    return rho_alpha(samples) <= tau

def simulate_daemon():
    activation = 1.0
    decay = 0.85
    death_threshold = 0.1
    tau = 0.5
    steps = 0
    transitions = []
    
    while activation > death_threshold and steps < 50:
        risk_ok = check_risk_bound(activation, tau)
        transitions.append((steps, activation, risk_ok))
        activation *= decay
        steps += 1
    
    return transitions

transitions = simulate_daemon()
unsafe_transitions = [(s, a, r) for s, a, r in transitions if a < 0.1 and not r]
safe_transitions = [(s, a, r) for s, a, r in transitions if a < 0.1 and r]

print(f"RESULT: steps={len(transitions)} unsafe_below_threshold={len(unsafe_transitions)} safe_below_threshold={len(safe_transitions)} tau=0.5")