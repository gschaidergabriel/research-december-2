// The invariant fn calculate_decay_factor(current_risk, tau) is trivial (always returns 0.85) and does not functionally check the premise; the risk constraint must prune the policy space Pi before loss minimization, not merely constrain the decay factor itself.
import random
random.seed(42)
def calculate_decay_factor(current_risk, tau, policy_risk_options):
    if current_risk > tau:
        # Must enforce pruning: only policies meeting <= tau are considered for decay update
        return 0.85 if any(r <= tau for r in policy_risk_options) else 0.0
    return 0.85
tau = 10.0
current_risk = 12.0
policy_risks = [15.0, 9.5, 11.0]
decay = calculate_decay_factor(current_risk, tau, policy_risks)
RESULT: Decay factor selection must be preemptively constrained by tau. 0.0