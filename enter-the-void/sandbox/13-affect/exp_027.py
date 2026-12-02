import random
import math

random.seed(42)

# Parameters based on daemon_mg/ACT-R decay (0.85) and risk threshold (0.8)
decay_rate = 0.85
risk_threshold = 0.5 # Example rho_alpha value
novelty_threshold = risk_threshold * decay_rate

# Toy state variables R_t, E_t (simplified)
R_t = "StateA"
E_t = "PossibilityM"
novelty = 0.95 # Example high novelty

# Check invariant I_ExplorationCondition
def check_exploration_threshold(novelty, rho_alpha_val):
    return novelty > rho_alpha_val * decay_rate

# Simulate decision based on the claim structure
if check_exploration_threshold(novelty, risk_threshold):
    policy_decision = "explore"
else:
    policy_decision = "rest"

result_line = f"RESULT: Exploration is prioritized when predicted novelty ({novelty:.2f}) exceeds risk-weighted decay ({novelty_threshold:.2f}). Decision: {policy_decision}"
print(result_line)