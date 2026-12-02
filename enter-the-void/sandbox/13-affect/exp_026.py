import random
import math

random.seed(42)

# Toy parameters reflecting the threshold claim
tau = 1.0
H_norm = 0.5
GoalActivation = 0.2
TE_u_R_t = 0.08

# Threshold calculation based on hypothesis
required_TE = (H_norm * tau / 10)

# Check the core condition
is_exploration_worthwhile = TE_u_R_t > required_TE

# Simulate R_t ≅ R'_t (True for this toy case)
is_equivalent = True

# Check implication condition (R_t ≅ R'_t AND GoalActivation > 0.1)
premise_met = is_equivalent and (GoalActivation > 0.1)

# Final outcome based on the implication
if premise_met and is_exploration_worthwhile:
    result_state = "Explore"
elif premise_met and not is_exploration_worthwhile:
    result_state = "Rest" # Below threshold, rest is better
else:
    # If premise is false (e.g., goal activation <= 0.1), we check for giving up context
    # Simplification: if premise fails, we assume not giving up based on this specific test.
    result_state = "Stable"

print(f"RESULT: {result_state} Measured_TE={TE_u_R_t:.4f} Required_TE={required_TE:.4f} Premise_Met={premise_met}")