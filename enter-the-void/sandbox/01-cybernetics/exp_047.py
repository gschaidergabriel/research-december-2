// comment line (free prose lives here)
import math
import random
random.seed(42)
def check_loop(R, R_prime, E, gain, tau):
    # Toy loop: R_{t+1} = F(R_t, E_t) -> F(R_t, E_t) + noise_impact
    # R ~ R' implies low divergence if gain is managed w.r.t tau
    # Simplified disturbance: E introduces bounded error
    dist_metric = abs(R[0] - R_prime[0]) * gain + abs(E[0]) * 0.1
    # Check for compensation within tau
    return dist_metric <= tau

R_t = [10.0]
R_prime_t = [10.001] # Close enough for structural equivalence in toy model
E_t = [0.5] # Disturbance
gain = 0.5 # Implicit control gain
tau = 0.1 # Catastrophic bound

stable = check_loop(R_t, R_prime_t, E_t, gain, tau)
print(f"RESULT: Compensatory stability achieved, Stable={stable}, Disturbance_Metric={abs(R_t[0]-R_prime_t[0])*gain+abs(E_t[0])*0.1}")