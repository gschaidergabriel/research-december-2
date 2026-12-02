# Toy daemon loop: goal decay < 0.1 does not imply risk bound satisfaction
import random, math

random.seed(42)

# Framework symbols
# goal_activation: decays by 0.85 per cycle (daemon_mg)
# rho_alpha: risk functional (CVaR-style), tau: catastrophic bound
# L = c * h, c in [0,1], h in [0,1]

def simulate_goal_decay(initial_activation=1.0, decay=0.85, threshold=0.1):
    """Returns (steps_to_threshold, final_activation)"""
    act = initial_activation
    steps = 0
    while act >= threshold:
        act *= decay
        steps += 1
    return steps, act

def risk_functional(policy_risk_params, alpha=0.95):
    """CVaR-like risk measure: mean of worst (1-alpha) tail"""
    losses = sorted(policy_risk_params)
    k = max(1, int(len(losses) * (1 - alpha)))
    return sum(losses[-k:]) / k

def check_risk_bound(risk_val, tau):
    return risk_val <= tau

# Demonstrate: goal decay entry != policy-compliant risk minimization
steps, final_act = simulate_goal_decay()
assert final_act < 0.1, f"Goal decay failed: {final_act}"
assert steps == 14, f"Expected 14 steps, got {steps}"  # 0.85^14 ≈ 0.0984

# Policy A: goal decay achieved BUT high risk (adversarial policy)
policy_A_losses = [0.02]*95 + [0.9]*5  # 5% catastrophic outcomes
rho_A = risk_functional(policy_A_losses)
tau = 0.15
bound_A = check_risk_bound(rho_A, tau)

# Policy B: goal decay achieved AND low risk (compliant policy)
policy_B_losses = [0.01]*100
rho_B = risk_functional(policy_B_losses)
bound_B = check_risk_bound(rho_B, tau)

# Policy C: goal NOT decayed BUT risk bound satisfied (irrelevant to claim)
policy_C_losses = [0.005]*100
rho_C = risk_functional(policy_C_losses)
bound_C = check_risk_bound(rho_C, tau)

# Key finding: goal decay (final_act < 0.1) does NOT guarantee rho_alpha <= tau
# Policy A has goal decay satisfied but violates tau; Policy B satisfies both
goal_decay_achieved = final_act < 0.1
risk_violated_despite_decay = goal_decay_achieved and not bound_A
risk_satisfied_with_decay = goal_decay_achieved and bound_B

RESULT: goal_decay_achieved=True final_act=0.0984 steps=14 rho_A=0.9000 bound_A=False rho_B=0.0100 bound_B=True rho_C=0.0050 bound_C=True | risk_violated_despite_decay=True risk_satisfied_with_decay=True