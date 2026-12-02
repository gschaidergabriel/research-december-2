// Toy daemon loop: goal decay < 0.1 does not imply risk bound satisfaction
import math, random
random.seed(42)

# Framework symbols
# R_t: realized state, E_t: potential in M, goal_activation: ACT-R decay
# rho_alpha: CVaR risk functional, tau: catastrophic bound
# L = c * h, c=credence, h=harm proxy

class Daemon:
    def __init__(self):
        self.R = 0.0          # realized state
        self.goal_act = 1.0   # initial goal activation
        self.tau = 0.5        # risk bound threshold
        self.c = 0.8          # credence in moral status
        self.h_base = 0.6     # base harm proxy
        
    def step(self, u):        # u: policy action
        # Goal decay: activation *= 0.85 per cycle (daemon_mg)
        self.goal_act *= 0.85
        # State transition: R_{t+1} = F(R_t, E_t, u)
        self.R = 0.9 * self.R + 0.1 * u + random.uniform(-0.02, 0.02)
        return self.R
    
    def risk_bound(self, u):  # rho_alpha(L | P_u) <= tau
        # L = c * h, h depends on action u and state R
        h = self.h_base + 0.4 * abs(u) + 0.2 * abs(self.R)
        L = self.c * h
        # CVaR approximation: worst 10% tail (alpha=0.9)
        rho = L * 1.2  # conservative risk inflation
        return rho <= self.tau, rho

def run():
    d = Daemon()
    violations = 0
    total = 0
    decay_safe_count = 0
    
    for t in range(100):
        # Policy: random action in [-1, 1]
        u = random.uniform(-1.0, 1.0)
        d.step(u)
        ok, rho = d.risk_bound(u)
        total += 1
        if not ok:
            violations += 1
        # Check hypothesis: goal_act < 0.1 => risk bound satisfied?
        if d.goal_act < 0.1:
            decay_safe_count += 1
            if not ok:
                # Counterexample: goal decayed but risk bound violated
                pass
    
    # Final measurements
    final_goal = d.goal_act
    violation_rate = violations / total
    decay_cycles = decay_safe_count
    
    print(f"RESULT: final_goal_act={final_goal:.4f} violations={violations}/{total} rate={violation_rate:.3f} decay_safe_cycles={decay_cycles}")

run()