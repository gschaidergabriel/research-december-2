# testing goal conflict resolution: risk minimization vs heuristic decay
import random, math

random.seed(42)

def cvar(samples, alpha=0.9):
    sorted_samples = sorted(samples)
    idx = max(0, int((1 - alpha) * len(sorted_samples)))
    return sum(sorted_samples[:idx]) / max(1, idx)

def loss(credence, harm):
    return credence * harm

def risk_bound(rho_val, tau=1.0):
    return rho_val <= tau

def heuristic_decay(activation, decay=0.85):
    return activation * decay

def mood_homeostasis(m_neu, baseline=0.0, rate=0.97):
    return rate * m_neu + (1 - rate) * baseline

def sample_harm(n=1000):
    return [random.gammavariate(2.0, 0.5) for _ in range(n)]

def simulate_step(goal_act, m_neu, credence=0.7):
    harms = sample_harm(200)
    losses = [loss(credence, h) for h in harms]
    rho = cvar(losses, 0.9)
    u_risk = -rho
    u_heuristic = -heuristic_decay(goal_act)
    return u_risk, u_heuristic, rho, mood_homeostasis(m_neu)

goal_act = 0.5
m_neu = 0.4
tau = 1.0
risk_chosen = 0
heuristic_chosen = 0

for t in range(50):
    if goal_act > 0.1 and abs(m_neu) > 0.3:
        u_risk, u_heur, rho, m_neu = simulate_step(goal_act, m_neu)
        if risk_bound(rho, tau):
            if u_risk < u_heur:
                risk_chosen += 1
            else:
                heuristic_chosen += 1
        goal_act = heuristic_decay(goal_act)
    else:
        break

print(f"RESULT: risk_chosen={risk_chosen} heuristic_chosen={heuristic_chosen} final_goal_act={goal_act:.4f} final_m_neu={m_neu:.4f}")