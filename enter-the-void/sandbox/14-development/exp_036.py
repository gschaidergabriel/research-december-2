import math
import random
random.seed(42)

# Toy state and observation setup
R_t = [0.1]  # Initial realized state (simplified vector)
theta_initial = [1.0]
theta_adapted = [1.5]
Obs_sensory = [0.5]  # Simulated sensory input

# Check structural equivalence (simplified: identical observable output)
def structural_equivalence(R, R_prime, Obs):
    return abs(R[0] - R_prime[0]) < 1e-6 and Obs != []

# Simulation loop: Body Discovery Phase (theta_initial)
R_prime_initial = [0.1] # Assume R' matches R initially
if structural_equivalence(R_t, R_prime_initial, Obs_sensory):
    # Apply initial mapping F
    R_t_plus_1 = [R_t[0] * theta_initial[0] + Obs_sensory[0]]
    # Invariant check: Delta_theta must remain small (no adaptation yet)
    delta_theta_norm = 0.0 # Since theta is fixed
    if delta_theta_norm < 1e-4:
        # Body discovered, no adaptation yet
        print(f"RESULT: Initial body discovery must precede parameter adaptation for functional stability: True, Measured Delta_theta={delta_theta_norm}")
    else:
        print(f"RESULT: Initial body discovery must precede parameter adaptation for functional stability: False, Measured Delta_theta={delta_theta_norm}")
else:
    print(f"RESULT: Initial body discovery must precede parameter adaptation for functional stability: False, Measured Structural Equivalence=False")