import random
import math

# Setup constants based on the claim structure
TAU = 0.05  # Assuming tau is small for a testable bound, e.g., 5% of max loss
DECAY_RATE = 0.85
MIN_ACTIVATION = 0.1

# Test scenario: Activation just above threshold
goal_act_t = 0.11

# Check the functional constraint: 0.85 * GoalActivation(R_t) >= 0.1 + (tau / 100)
lhs = DECAY_RATE * goal_act_t
rhs = MIN_ACTIVATION + (TAU / 100.0)

is_constrained = lhs >= rhs

# Simulate the required condition (R_t ≅ R'_t AND GoalActivation(R_t) > 0.1)
# In a toy model, we assume this structural equivalence holds if activation > 0.1
condition_met = goal_act_t > MIN_ACTIVATION

# Final check based on the hypothesis structure
final_check = condition_met and is_constrained

result_value = (lhs, rhs, final_check)
print(f"RESULT: LHS={lhs:.4f} RHS={rhs:.4f} ConstraintMet={final_check}")