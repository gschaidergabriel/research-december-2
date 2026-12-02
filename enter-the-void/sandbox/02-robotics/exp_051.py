import random
random.seed(42)
tau = 0.05
initial_activation = 1.0
decay_factor = 0.85
cycles = 10
activation = initial_activation
for i in range(cycles):
    activation *= decay_factor
assert activation >= tau
RESULT: cycles=10 activation_final=0.196874404371875 tau=0.05