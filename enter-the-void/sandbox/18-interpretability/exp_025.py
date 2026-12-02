import random
import math

random.seed(42)

# Toy implementation: R ≅ R' means state features are proportional/identical
# We test if the risk reduction rate is bounded by the normalized entropy / tau
def check_convergence(R_t, R_prime_t, tau, eta):
    if R_t != R_prime_t:
        return False
    
    # Simplified H_norm calculation (assuming fixed K=4 states for toy model)
    # H = -sum(p log2 p). If R_t is stable, H_norm approaches 0.
    # Using a placeholder stable entropy value.
    H_norm_t = 0.1 
    
    # Check invariant I_EquivRiskDecay
    delta_rho = 0.05
    bound = eta * H_norm_t / tau
    return delta_rho <= bound

# Simulation parameters
tau_sim = 10
eta_sim = 0.1
R_t_stable = [1, 2, 3]
R_prime_t_stable = [1, 2, 3]

is_convergent = check_convergence(R_t_stable, R_prime_t_stable, tau_sim, eta_sim)
result_val = 0.05 <= (0.1 * 0.1 / 10)

print(f"RESULT: {is_convergent} {result_val}")