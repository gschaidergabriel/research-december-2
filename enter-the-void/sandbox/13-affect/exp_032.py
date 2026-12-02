import math, random
random.seed(42)
T = 23.0
mood_decay_factor = 0.97
half_life_cycles = 23
tau_mood = half_life_cycles
decay_threshold = 1.0 - math.exp(-T / tau_mood)
rho_alpha = 0.1
tau = 1.0
if rho_alpha < tau and novelty > decay_threshold:
    action = "explore"
else:
    action = "rest"
result_str = f"RESULT: action_taken={action} decay_threshold={decay_threshold:.4f} rho_alpha={rho_alpha} tau={tau}"
print(result_str)