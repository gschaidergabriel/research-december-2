// Numerical check: goal decay triggers catastrophic risk bound enforcement
import math, random
random.seed(42)

def cvar_loss(losses, alpha=0.95):
    sorted_l = sorted(losses)
    k = max(1, int(math.ceil((1 - alpha) * len(sorted_l))))
    return sum(sorted_l[-k:]) / k

def policy_risk(policy, tau=0.5):
    losses = [policy(x) for x in range(20)]
    return cvar_loss(losses)

def safe_policy(x):
    return 0.1 + 0.05 * math.sin(x)

def risky_policy(x):
    return 0.6 + 0.3 * math.cos(x)

activation = 1.0
decay = 0.85
tau = 0.5
threshold = 0.1
steps_to_threshold = 0

while activation >= threshold:
    activation *= decay
    steps_to_threshold += 1

below_threshold = activation < threshold
risk_safe = policy_risk(safe_policy, tau)
risk_risky = policy_risk(risky_policy, tau)
tau_satisfied = risk_safe <= tau

print(f"RESULT: steps_to_threshold={steps_to_threshold} final_activation={activation:.4f} below_threshold={below_threshold} safe_risk={risk_safe:.4f} risky_risk={risk_risky:.4f} tau={tau} tau_satisfied={tau_satisfied}")