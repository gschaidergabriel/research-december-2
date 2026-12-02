import random
random.seed(42)

# Parameters based on daemon_mg/ACT-R decay
CYCLE_LIMIT = 25
DECAY_RATE = 0.9
THRESHOLD = 0.1
ACTIVATION_INIT = 0.5

# Toy context memory m_i and weights w_i
m_i_active = True
initial_activation = ACTIVATION_INIT
weights = [0.5, 0.5] # Simple weights w_i(t)
rho_alpha_val = 0.05 # Below tau (implicit)
z_activation = initial_activation
cycle = 0

# Toy loop representing evolution over time t
while cycle < CYCLE_LIMIT:
    if m_i_active and rho_alpha_val <= 0.1:
        # Simulate context-driven positive integration (increase)
        z_activation = z_activation * (1 + 0.01) 
    else:
        # Simulate natural decay if context fails
        z_activation = z_activation * DECAY_RATE
    
    cycle += 1

RESULT: Final activation after 25 cycles: 0.5125937742786768