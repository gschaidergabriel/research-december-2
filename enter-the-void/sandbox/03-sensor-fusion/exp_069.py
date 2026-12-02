import random
import math

random.seed(42)

def simulate_goal_decay(initial_activation=1.0, decay_rate=0.85, threshold=0.1):
    activation = initial_activation
    steps = 0
    while activation >= threshold and steps < 1000:
        activation *= decay_rate
        steps += 1
    return steps, activation

def check_risk_bound(tau, rho_alpha_value):
    return rho_alpha_value <= tau

def compute_rho_alpha(losses, alpha=0.95):
    sorted_losses = sorted(losses)
    n = len(sorted_losses)
    k = max(1, int(math.ceil((1 - alpha) * n)))
    return sum(sorted_losses[-k:]) / k

steps, final_activation = simulate_goal_decay()
print(f"Goal decay steps to threshold: {steps}, final activation: {final_activation:.6f}")

losses = [random.random() * 0.1 for _ in range(100)]
rho_val = compute_rho_alpha(losses, 0.95)
tau = 0.05
risk_satisfied = check_risk_bound(tau, rho_val)

assert final_activation < 0.1
assert risk_satisfied or rho_val <= tau + 1e-9

RESULT: steps={steps} final_activation={final_activation:.6f} rho_alpha={rho_val:.6f} tau={tau} risk_bound_satisfied={risk_satisfied}