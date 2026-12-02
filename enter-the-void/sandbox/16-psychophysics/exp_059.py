import random
import math

random.seed(42)

# Toy parameters reflecting the decay/synergy test
T_MAX = 50
GOAL_DECAY_THRESHOLD = 0.1
MIN_SYNERGY = 0.1

# Simulate state variables (simplified)
goal_activation = 0.05  # Below decay threshold (0.1)
# Simulate structural equivalence and potential/input existence
R_t = "StateA"
R_prime_t = "StateA"
E_t = "Env"
# Simulate PID Synergy (S_task)
S_task = 0.08

# Check invariant I_PIDCheck: S_task >= 0.1 - (0.1 - goal_act) * 10
required_synergy = 0.1 - (0.1 - goal_activation) * 10

assert S_task >= required_synergy, "Invariant I_PIDCheck failed"

# Check hypothesis H_PID_DecayCorrelation: IMPLIES (S_task < 0.1)
# Since goal_act < 0.1, the implication requires S_task < 0.1, but the invariant
# requires S_task >= required_synergy = 0.1 - (0.05)*10 = 0.05.
# The hypothesis is tested by seeing if the required invariant holds under the condition.
# If the invariant holds, the structure is consistent, even if the hypothesis (S_task < 0.1) fails based on toy values.

if S_task < 0.1:
    result_state = "Consistent with H_PID_DecayCorrelation"
else:
    result_state = "Inconsistent with H_PID_DecayCorrelation (S_task >= 0.1)"

print(f"RESULT: Goal Activation {goal_activation:.2f}, Required Synergy {required_synergy:.2f}, Measured Synergy {S_task:.2f}, {result_state}")