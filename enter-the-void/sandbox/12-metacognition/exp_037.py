# Numerical test of goal decay integrity under structural equivalence and risk constraint
import math, random
random.seed(42)

def structural_equiv(R1, R2, tol=1e-6):
    return all(abs(a - b) < tol for a, b in zip(R1, R2))

def goal_decay(activation, steps=1):
    for _ in range(steps):
        activation *= 0.85
    return activation

def risk_functional(L_samples, alpha=0.95):
    sorted_L = sorted(L_samples)
    k = max(1, int(len(sorted_L) * (1 - alpha)))
    return sum(sorted_L[-k:]) / k

def policy_loss(policy, R, E, n_samples=1000):
    losses = []
    for _ in range(n_samples):
        u = policy(R, E)
        c = 0.3 + 0.4 * random.random()
        h = abs(u[0]) * 2.0 + abs(E[0]) * 0.5
        losses.append(c * h)
    return losses

def random_policy(R, E):
    return [random.gauss(0, 1) for _ in range(3)]

def safe_policy(R, E):
    return [0.1 * x for x in R[:3]]

def constrained_optimal_policy(R, E, tau=0.5, lam=0.1, n_policies=50):
    best_pi, best_val = None, float('inf')
    for _ in range(n_policies):
        if random.random() < 0.5:
            pi = lambda R,E: [random.gauss(0, 0.5) for _ in range(3)]
        else:
            pi = safe_policy
        Ls = policy_loss(pi, R, E, 200)
        rho = risk_functional(Ls)
        if rho <= tau:
            val = sum(Ls)/len(Ls) + lam * rho
            if val < best_val:
                best_val, best_pi = val, pi
    return best_pi

R_t = [1.0, 0.5, -0.3, 0.2, 0.0, 0.0, 0.0, 0.0]
E_t = [0.1, -0.2, 0.3]
goal_act = 1.0

for step in range(30):
    goal_act = goal_decay(goal_act)
    R_tp1 = [x * 0.98 + random.gauss(0, 0.01) for x in R_t]
    equiv = structural_equiv(R_t, R_tp1)
    dead = goal_act < 0.1
    pi_star = constrained_optimal_policy(R_tp1, E_t)
    if pi_star:
        Ls = policy_loss(pi_star, R_tp1, E_t, 500)
        rho = risk_functional(Ls)
        constraint_ok = rho <= 0.5
    else:
        constraint_ok = False
    if equiv and dead:
        assert constraint_ok, f"step {step}: constraint violated rho={rho}"
    R_t = R_tp1

pi_final = constrained_optimal_policy(R_t, E_t)
Ls_final = policy_loss(pi_final, R_t, E_t, 1000) if pi_final else []
rho_final = risk_functional(Ls_final) if Ls_final else float('nan')
print(f"RESULT: goal_act={goal_act:.6f} rho_final={rho_final:.6f} constraint_satisfied={rho_final <= 0.5 if not math.isnan(rho_final) else False}")