import math
import random

random.seed(42)

# Toy parameters reflecting the claim thresholds
GOAL_DECAY_RATE = 0.85
MOOD_HOMEOSTASIS_FACTOR = 0.97 # From daemon_mg
ACTIVATION_THRESHOLD = 0.1
LAMBDA_FT_THRESHOLD = 0.05
TAU_BOUND = 1.0

# Simulated state and costs
R_t = 1.0
L_current = 0.1 * (1.0 - 0.97)  # Small ethical loss
H_R_t_plus_1_increase = 0.08  # Novelty benefit
marginal_utility_gain = 0.07

# Check conditions for exploration payoff
exploration_payoff_check = (H_R_t_plus_1_increase * 0.5) > L_current and \
                           (marginal_utility_gain > (GOAL_DECAY_RATE - 0.9) * 10) and \
                           (R_t < 0.9) # Proxy for not hitting lambda_FT limit

# Check risk constraint (Invariant check proxy)
risk_bound_ok = L_current <= TAU_BOUND

if exploration_payoff_check and risk_bound_ok:
    decision = "EXPLORE"
elif marginal_utility_gain < (GOAL_DECAY_RATE - 0.9) * 10:
    decision = "GIVE_UP"
else:
    decision = "REST"

print(f"RESULT: Decision boundary defined by relative cost/benefit {decision}")