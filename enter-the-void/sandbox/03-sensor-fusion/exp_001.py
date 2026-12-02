// comment line Goal persistence requires consolidation events to overcome ACT-R decay rates
import math
import random
random.seed(42)
initial_activation = 1.0
decay_factor = 0.85
consolidation_factor = 0.9
goal_size = 1
cycles = 10
for i in range(cycles):
    activation = initial_activation * (decay_factor ** i)
    if activation < 0.1:
        break
    activation_after_consolidation = activation * consolidation_factor
    if activation_after_consolidation < 0.1 and i > 0:
        break
    initial_activation = activation_after_consolidation
measured_activation = initial_activation
result_str = f"RESULT: Final activation {measured_activation:.4f} Goal size {goal_size}"
print(result_str)