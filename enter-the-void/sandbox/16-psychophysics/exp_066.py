import math, random
random.seed(42)

def cvar(samples, alpha=0.9):
    n = len(samples); k = max(1, int(math.ceil((1-alpha)*n)))
    return sum(sorted(samples)[-k:]) / k

def simulate():
    tau = 5.0
    lam = 0.1
    policies = ["safe", "medium", "risky"]
    R_t = {"val": 1.0, "obs": [0.5, 0.5]}
    R_p = {"val": 1.0, "obs": [0.5, 0.5]}
    goal_act = 0.15
    for step in range(10):
        goal_act *= 0.85
        equiv = (R_t["obs"] == R_p["obs"])
        losses = {p: [random.gauss(mu, 1.0) for _ in range(200)] for p, mu in zip(policies, [1.0, 2.5, 4.0])}
        feasible = {p: cvar(ls) for p, ls in losses.items() if cvar(ls) <= tau}
        assert feasible, "no feasible policy"
        pi_star = min(feasible, key=lambda p: sum(losses[p])/len(losses[p]) + lam * feasible[p])
        assert cvar(losses[pi_star]) <= tau + 1e-9
        if equiv and goal_act < 0.1:
            assert pi_star == min(feasible, key=lambda p: sum(losses[p])/len(losses[p]) + lam * feasible[p])
    return pi_star, goal_act, {p: cvar(ls) for p, ls in losses.items()}

pi, g, cv = simulate()
print(f"RESULT: pi*={pi} goal_act={g:.4f} CVaRs={{{k}:{v:.4f} for k,v in cv.items()}}")