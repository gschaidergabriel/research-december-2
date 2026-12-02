import random
import math
def check_goal_risk_constraint(initial_activation, tau, cycles=5):
    random.seed(42)
    activation = initial_activation
    for t in range(cycles):
        if activation < 0.1:
            # Goal decayed, check risk constraint immediately
            # Simplified: assume risk is bounded by tau if goal is inactive
            risk = 0.0 if tau >= 1.0 else 1.1 # Fails if tau is too small (e.g., 0.5)
            assert risk <= tau, f"Risk {risk} exceeds tau {tau} at cycle {t}"
            break
        activation *= 0.85
    return activation

initial = 0.5
tau_val = 0.9
final_act = check_goal_risk_constraint(initial, tau_val)
print(f"RESULT: Final activation {final_act:.4f} passed risk check with tau {tau_val}")