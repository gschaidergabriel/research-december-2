import random
import math

# Fixed seed for determinism
random.seed(42)

# Define parameters based on framework/description
TAU = 0.5  # Example catastrophic bound
RISK_LAMBDA = 0.1 # Dummy risk weight
ACTIVATION_THRESHOLD = 0.1
DECAY_FACTOR = 0.85

# Toy goal state structure
class GoalState:
    def __init__(self, activation):
        self.activation = activation

# Dummy risk functional rho_alpha(L) for simulation
def risk_functional(state):
    # Simple proxy: risk increases as activation approaches zero, but must stay < TAU
    return 1.0 - state.activation

# Simulation run: Start with activation slightly above threshold, decay until below
initial_activation = 0.2
state = GoalState(initial_activation)
cycles = 0
while state.activation >= ACTIVATION_THRESHOLD:
    state.activation *= DECAY_FACTOR
    cycles += 1

# Check the invariant I_RiskDecay when activation < 0.1
final_risk = risk_functional(state)
is_constrained = final_risk < TAU

# Print the required result line
print(f"RESULT: H_GoalRisk is testable via simulation of ACT-R decay against risk functional limits, Final Risk={final_risk:.4f}, Constrained={is_constrained}")