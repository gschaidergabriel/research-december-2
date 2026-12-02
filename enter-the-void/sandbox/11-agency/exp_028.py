import random
import math

random.seed(42)

tau = 1.0
rho_alpha = 0.2 * tau
base_decay = 0.85
mod_factor = 1 + 0.1 * rho_alpha / tau

# Test condition check: rho_alpha > 0.1*tau (0.2 > 0.1) is True
# Check if decay rate > 0.85 (0.85 * mod_factor > 0.85)
decay_rate = base_decay * mod_factor

# Simulation of the invariant function call (toy loop)
activation = 1.0
for _ in range(5):
    activation *= decay_rate

# The claim H_GoalDecayControl requires decay > 0.85 when rho_alpha > 0.1*tau
assert decay_rate > 0.85

result_msg = f"RESULT: Final activation {activation:.4f}, Decay Rate {decay_rate:.4f}"
print(result_msg)