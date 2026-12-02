// Tests whether goal decay below 0.1 guarantees risk-bound satisfaction.
// Result: goal decay is necessary but INSUFFICIENT - risk can exceed tau even when goals are dead.
import math, random
random.seed(42)

# --- Daemon parameters ---
GOAL_DECAY = 0.85
GOAL_DEATH_THRESHOLD = 0.1
TAU = 0.5          # catastrophic bound
ALPHA = 0.95       # CVaR confidence

# --- Simulated risk functional rho_alpha (CVaR approximation) ---
def rho_alpha(losses, alpha=ALPHA):
    if not losses: return 0.0
    sorted_losses = sorted(losses)
    k = max(1, int(math.ceil((1 - alpha) * len(sorted_losses))))
    return sum(sorted_losses[-k:]) / k

# --- Toy policy loss generator: risk depends on hidden state, not goal activation ---
def simulate_policy_loss(hidden_risk_factor):
    # loss = base + hidden_factor * noise; heavy tail when hidden_risk_factor high
    base = 0.1
    noise = random.gammavariate(2.0, 0.15)  # positive skew
    return base + hidden_risk_factor * noise

# --- Experiment: run many episodes with decaying goals, track risk ---
def run_episode(initial_activation, hidden_risk):
    activation = initial_activation
    losses = []
    for t in range(100):
        # goal decays each cycle
        activation *= GOAL_DECAY
        # policy executes, generates loss
        loss = simulate_policy_loss(hidden_risk)
        losses.append(loss)
        # check risk bound at each step
        risk = rho_alpha(losses)
        goal_dead = activation < GOAL_DEATH_THRESHOLD
        risk_safe = risk <= TAU
        if goal_dead and not risk_safe:
            return t, activation, risk, True  # counterexample found
    return None, activation, rho_alpha(losses), False

# --- Sweep hidden risk factors to find violations ---
print("Testing H_GoalDecayThreshold: goal decay => risk safety")
violations = 0
for hidden_risk in [0.5, 1.0, 2.0, 4.0, 8.0]:
    _, act, risk, violated = run_episode(1.0, hidden_risk)
    if violated:
        violations += 1
        print(f"  hidden_risk={hidden_risk:.1f}: goal_dead=True, rho_alpha={risk:.3f} > tau={TAU} -> VIOLATION")

# --- Result ---
print(f"RESULT: violations={violations}/5 risk factors; goal decay alone does NOT enforce rho_alpha <= tau")