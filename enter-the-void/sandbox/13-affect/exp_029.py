import random, math

random.seed(42)

# ---- Framework symbols as minimal numerics ----
# Goal activation decay (ACT-R): activation *= 0.85 per cycle
# Risk functional rho_alpha: use CVaR approximation at alpha=0.95
# Catastrophic bound tau
TAU = 1.0
ALPHA = 0.95

# Policies: each is a loss distribution (list of samples)
POLICIES = {
    "explore":   [0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.2, 1.5],   # higher variance
    "rest":      [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4],      # low risk
    "give_up":   [0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05], # minimal but opportunity cost
}

def cvar(samples, alpha=ALPHA):
    """Conditional Value-at-Risk (CVaR) = mean of worst (1-alpha) tail."""
    s = sorted(samples)
    k = max(1, int(math.ceil((1 - alpha) * len(s))))
    return sum(s[-k:]) / k

def expected_loss(samples):
    return sum(samples) / len(samples)

def select_policy_risk_sensitive():
    """pi* = argmin_pi rho_alpha(L | P_pi) subject to rho_alpha <= tau."""
    feasible = {name: cvar(losses) for name, losses in POLICIES.items() if cvar(losses) <= TAU}
    if not feasible:
        return None, float('inf')
    return min(feasible.items(), key=lambda kv: kv[1])

def select_policy_deterministic_decay():
    """Baseline: pick policy with lowest expected loss (ignores tail risk)."""
    return min(POLICIES.items(), key=lambda kv: expected_loss(kv[1]))[0]

# ---- Simulation ----
goal_activation = 1.0
goal_conflicts = 2  # > 1 triggers conflict resolution
cycles = 0
risk_selections = 0
decay_selections = 0
violations_risk = 0
violations_decay = 0

while goal_activation >= 0.01 and cycles < 50:
    cycles += 1
    goal_activation *= 0.85  # ACT-R decay
    
    if goal_activation < 0.1 and goal_conflicts > 1:
        # Conflict zone: compare risk-sensitive vs deterministic decay
        pi_risk, rho_risk = select_policy_risk_sensitive()
        pi_decay = select_policy_deterministic_decay()
        rho_decay = cvar(POLICIES[pi_decay])
        
        risk_selections += 1
        decay_selections += 1
        
        if rho_risk > TAU:
            violations_risk += 1
        if rho_decay > TAU:
            violations_decay += 1

# ---- Result ----
print(f"RESULT: cycles={cycles} final_activation={goal_activation:.4f} risk_sel={risk_selections} decay_sel={decay_selections} risk_violations={violations_risk} decay_violations={violations_decay}")