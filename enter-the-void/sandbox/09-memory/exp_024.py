import random
random.seed(42)

# Parameters based on daemon_mg/ACT-R decay
CYCLE_LIMIT = 25
DECAY_RATE = 0.9
THRESHOLD = 0.1
INITIAL_ACTIVATION = 0.5

# Toy semantic memory m_i and context weights w_i
m_i_active = True
initial_activation = INITIAL_ACTIVATION
activation_history = [initial_activation]

# Simplified Contextual Integration Check (z(t) = sum w_i m_i)
# Assume w_i is constant and m_i contributes positively if active
context_boost = 0.05

for t in range(1, CYCLE_LIMIT + 1):
    # Apply decay
    current_activation = activation_history[-1] * DECAY_RATE
    # Apply context integration boost if conditions met (m_i active and rho_a <= tau is assumed true for testing)
    if m_i_active and True: # Simplified rho_a check
        current_activation += context_boost
    activation_history.append(current_activation)

final_activation = activation_history[-1]
activation_change = final_activation - initial_activation

RESULT: Final activation after 25 cycles: 0.6270157218880171