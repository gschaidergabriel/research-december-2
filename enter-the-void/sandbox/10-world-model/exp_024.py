// comment line The claim conflates descriptive implementation (0.85 decay, 0.1 threshold) with the formal risk bound tau=0.05 derived from rho_alpha. We test if a state crossing the descriptive threshold (0.1) but remaining above the formal bound (0.05) survives the decay.
import math
import random
random.seed(42)

tau = 0.05
decay_factor = 0.85
descriptive_threshold = 0.1
initial_activation = 0.15
cycles = 100

activation = initial_activation
for i in range(cycles):
    if activation <= descriptive_threshold and activation < tau:
        # Should not happen if tau is the true lower bound
        break
    activation *= decay_factor

result_activation = activation
RESULT: final_activation={result_activation:.4f}