// The claim is tested by simulating the ACT-R decay rule (activation *= 0.9) and verifying the 0.1 threshold within 40 cycles.
import random
random.seed(42)
initial_activation = 1.0
cycles = 40
decay_factor = 0.9
activation = initial_activation
for i in range(1, cycles + 1):
    activation *= decay_factor
    if activation < 0.1:
        break
result_activation = activation
result_cycles = i if i <= cycles else cycles
RESULT: Activation at cycle {result_cycles} is {result_activation:.4f}