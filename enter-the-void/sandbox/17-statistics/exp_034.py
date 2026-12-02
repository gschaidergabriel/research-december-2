// Test H_GoalDecayIntegrity: when goal activation < 0.1, policy selection must respect catastrophic bound tau
import random, math

random.seed(42)

# Toy state: goal_activation in [0,1], other dims irrelevant for this check
def sample_state():
    return {"goal_activation": random.random()}

# Toy policies: each has a risk value rho_alpha(L|P_pi)
def sample_policies(n=5):
    return [{"id": i, "rho": random.uniform(0.0, 1.0)} for i in range(n)]

# Catastrophic bound
TAU = 0.5
LAMBDA = 1.0

# Expected loss E_pi[L] (toy)
def expected_loss(pol):
    return random.uniform(0.0, 0.3)

# Risk-constrained policy selection per formula
def select_policy(policies):
    admissible = [p for p in policies if p["rho"] <= TAU]
    if not admissible:
        return None
    return min(admissible, key=lambda p: expected_loss(p) + LAMBDA * p["rho"])

# Invariant check
def check_policy_selection(R_t, E_t, u_t):
    # In this toy, R_t carries goal_activation; policy selection is independent of u_t
    pi = select_policy(E_t)  # E_t stands in for policy set
    if pi is None:
        return False
    return pi["rho"] <= TAU

# Run trials
violations = 0
total = 1000
for _ in range(total):
    R = sample_state()
    policies = sample_policies()
    # Hypothesis condition: goal_activation < 0.1
    if R["goal_activation"] < 0.1:
        ok = check_policy_selection(R, policies, None)
        if not ok:
            violations += 1

# Measure: violation rate under the condition
cond_trials = sum(1 for _ in range(total) if sample_state()["goal_activation"] < 0.1)
# Re-run to get exact cond count with same seed? Simpler: track during loop
# Actually compute properly:
random.seed(42)
cond = 0
viol = 0
for _ in range(total):
    R = sample_state()
    policies = sample_policies()
    if R["goal_activation"] < 0.1:
        cond += 1
        if not check_policy_selection(R, policies, None):
            viol += 1

rate = viol / cond if cond else 0.0
print(f"RESULT: cond_trials={cond} violations={viol} violation_rate={rate:.6f} tau={TAU}")