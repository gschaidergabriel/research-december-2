import random
import math
random.seed(42)

# Toy state structure mimicking relevant components
class State:
    def __init__(self, activation, novelty, vgp):
        self.activation = activation
        self.novelty = novelty
        self.vgp = vgp
        
# Simulate conditions: Activation < 0.1, VGP > 0, High Normalized Entropy (proxy for H_norm > 0.9)
R_t = State(activation=0.05, novelty=0.7, vgp=1.2) 

# Function implementation based on the provided logic
def CheckExplorationThreshold(R_t, activation):
    if activation < 0.1 and R_t.novelty > 0.5:
        # In this deterministic test, we assume high entropy condition is met 
        # if novelty > 0.5 triggers the positive exploration path
        return True
    return False

# Execute check
exploration_observed = CheckExplorationThreshold(R_t, R_t.activation)

# Output result format
print(f"RESULT: Exploration observed: {exploration_observed}, Activation: {R_t.activation}, Novelty: {R_t.novelty}")