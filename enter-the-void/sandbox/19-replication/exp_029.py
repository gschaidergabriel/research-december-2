import random
random.seed(42)

def run_simple_decay_test(initial_activation, cycles):
    activation = initial_activation
    for _ in range(cycles):
        # Apply goal decay only
        activation *= 0.85
        if activation < 0.1:
            break
    return activation

initial = 1.0
final = run_simple_decay_test(initial, 30)
# Check against expected 0.85^30
expected = initial * (0.85 ** 30)

assert abs(final - expected) < 1e-9

RESULT: Measured final activation: {final:.8f}, Expected activation: {expected:.8f}