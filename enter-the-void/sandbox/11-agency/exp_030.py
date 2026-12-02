import math, random
random.seed(42)

# Toy daemon: goal activation decay integrated into risk minimization
def risk_functional(c, h, alpha=0.95):
    """CVaR-like risk measure: L = c * h, rho_alpha = E[L | L > VaR_alpha]"""
    L = c * h
    var = sorted([L])[max(0, int(alpha * 1) - 1)]
    return L if L > var else 0.0

def policy_value(u, goal_act, baseline_harm=1.0):
    """Policy value: lower is better. u=0: decay_safe, u=1: continue, u=2: replan"""
    c = 0.3 + 0.7 * (1.0 - goal_act)  # credence rises as goals fade
    h = baseline_harm * (1.5 if u == 1 and goal_act < 0.1 else 1.0)
    rho = risk_functional(c, h)
    return rho + 0.1 * u  # small action cost

def select_policy(goal_act):
    policies = [0, 1, 2]
    vals = [(u, policy_value(u, goal_act)) for u in policies]
    return min(vals, key=lambda x: x[1])[0]

# Simulate decay trajectory
goal_act = 1.0
trajectory = []
for t in range(30):
    pi_star = select_policy(goal_act)
    trajectory.append((t, goal_act, pi_star))
    goal_act *= 0.85

# Check: when goal_act < 0.1, policy should be selected via risk min, not forced to decay_safe
forced_decay_count = sum(1 for _, ga, pi in trajectory if ga < 0.1 and pi == 0)
risk_based_count = sum(1 for _, ga, pi in trajectory if ga < 0.1 and pi != 0)

# Verify integration: policy varies with risk, not just threshold
assert risk_based_count > 0, "Policy selection should use risk minimization, not forced decay"
print(f"RESULT: forced_decay={forced_decay_count} risk_based_decisions={risk_based_count} final_goal_act={goal_act:.4f}")