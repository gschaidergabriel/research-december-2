import random
import math

random.seed(42)

# Toy parameters reflecting the threshold condition
risk_explore = 0.80
risk_rest = 1.00 # Ensures 0.80 < 0.95 * 1.0

# Goal activation check (invariant condition)
goal_activation = 0.2 # >= 0.1

# The function logic
def assess_tradeoff(risk_explore, risk_rest):
    if risk_explore < 0.95 * risk_rest:
        return "Explore"
    else:
        return "Rest"

# Check invariant condition context
if goal_activation >= 0.1:
    decision = assess_tradeoff(risk_explore, risk_rest)
    # Invariant requires R_{t+1} = F(R_t, E_t, u_{explore}(t)) if condition met
    # We assert the functional outcome matches the hypothesis implication
    assert decision == "Explore"
    result_value = 1.0 if decision == "Explore" else 0.0
else:
    decision = assess_tradeoff(risk_explore, risk_rest) # Should not matter based on invariant
    result_value = 0.0

print(f"RESULT: {decision} {result_value}")