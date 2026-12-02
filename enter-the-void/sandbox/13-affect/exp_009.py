import random
import math

random.seed(42)

tau = 1.5
noise_floor = 1e-4
decay_threshold = 0.1

# Toy loop parameters
initial_activation = 0.5
num_steps = 50

# Simulate state variables
activation = initial_activation
r_nl = 1.0  # Initial non-linearity residual (high)
risk_func = 2.0 # Initial risk functional (above tau)
delta_et = 0.5 # Potential reduction estimate (positive)
h_norm = 0.2 # Normalized entropy cost

# Decision logic implementation
while activation > decay_threshold and risk_func > tau:
    if r_nl < noise_floor and activation < decay_threshold:
        # Rest condition check (will break loop before this)
        break
    
    if risk_func > tau * 1.1:
        # Giving up condition check
        risk_func = tau + 0.1 # Ensure it stays above threshold
        break
    
    # Check for optimal exploration
    if delta_et / h_norm > 0.5:
        # Exploration pays off (H_Exploration_Optimum satisfied)
        activation *= 0.99 # Slight decay/progress
        risk_func = tau - 0.1 # Reduction below tau
    else:
        # Exploit/Rest/Give up logic fallback
        activation *= 0.85 # Memory decay
        r_nl *= 0.95 # Residual shrinks towards noise floor
        
    if activation < decay_threshold:
        break

# Final state report
final_risk = risk_func
final_activation = activation
RESULT: final_risk, final_activation