import random
random.seed(42)

# Toy parameters reflecting the decay and bound
tau = 0.5  # Catastrophic bound threshold
initial_activation = 1.0
decay_factor = 0.85
cycles = 10
risk_per_cycle = 0.02

activation = initial_activation
is_bound_violated = False

for t in range(cycles):
    if activation > 0.1:
        # Simulate risk calculation for the current state
        current_risk = risk_per_cycle * (t + 1) * 0.1
        if current_risk > tau:
            is_bound_violated = True
            break
        activation *= decay_factor
    else:
        break

final_activation = activation
final_risk = risk_per_cycle * (cycles) * 0.1 if not is_bound_violated else tau

RESULT: Predicted behavior change follows if H_GoalRiskBound is true, FinalActivation=%.4f, FinalRisk=%.4f
print(f"RESULT: Predicted behavior change follows if H_GoalRiskBound is true, FinalActivation={final_activation:.4f}, FinalRisk={final_risk:.4f}")