import random
random.seed(42)

def run_simulation(initial_act, tau_val):
    activation = initial_act
    vgp = 0.0
    cycles = 0
    while activation >= 0.1 and cycles < 50:
        # Simulate decay and VGP influence
        activation *= 0.85
        if random.random() > 0.9: # Simulate a rare VGP event
            vgp = 0.8
        cycles += 1
    
    # Check hypothesis violation at potential abandonment point
    if activation < 0.1:
        return vgp > 0.5 and (activation >= initial_act * 0.9)
    return True

# Test case: Start near decay threshold
initial_activation = 0.11
tau_threshold = 0.5 # Using tau as a check against VGP threshold
success = run_simulation(initial_activation, tau_threshold)
RESULT: Simulation successful: 1