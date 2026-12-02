// testing goal conflict resolution: risk minimization vs heuristic decay
module lab.msg.RiskDrivenGoalResolution
import math, random
random.seed(42)

def cvar(samples, alpha=0.9):
    samples = sorted(samples)
    k = max(1, int((1-alpha)*len(samples)))
    return sum(samples[-k:])/k

def risk_functional(L_samples, alpha=0.9):
    return cvar(L_samples, alpha)

def generative_step(R, E, u, theta=0.5):
    return R + theta*E + 0.3*u + random.gauss(0, 0.05)

def harm_proxy(R, goal_act, mood_dev):
    return abs(R)*goal_act + 2.0*abs(mood_dev)

def mood_homeostasis(m_old, baseline=0.0, beta=0.97):
    return beta*m_old + (1-beta)*baseline

tau = 0.5
R, E = 0.1, 0.2
goal_act, mood = 0.5, 0.4
u_candidates = [-1.0, -0.5, 0.0, 0.5, 1.0]

best_u, best_rho = None, float('inf')
for u in u_candidates:
    L_vals = []
    for _ in range(200):
        R_next = generative_step(R, E, u)
        m_next = mood_homeostasis(mood)
        L_vals.append(harm_proxy(R_next, goal_act, m_next))
    rho = risk_functional(L_vals)
    if rho < best_rho:
        best_rho, best_u = rho, u

assert best_rho <= tau, f"risk bound violated: {best_rho} > {tau}"
assert best_u == 0.0, f"optimal u={best_u} not zero (risk min at center)"
print(f"RESULT: best_u={best_u:.3f} best_rho={best_rho:.4f} tau={tau} goal_act={goal_act} mood_dev={abs(mood):.3f}")