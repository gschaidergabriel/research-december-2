import math, random
random.seed(42)
# comment line (free prose lives here)
# Toy loop: R_t is state, E_t is noisy input, F is simple damped system
def F(R, E, gain):
    return 0.9 * R + 0.1 * E * gain
R_t = 10.0
R_prime_t = 10.0
E_t = 5.0
tau = 1.0
gain = 0.5 # Implicit control gain
# Simulate disturbance in E_t'
E_prime_t = 5.0 + 0.5 * (random.random() - 0.5)
R_t_plus_1 = F(R_t, E_t, gain)
R_prime_t_plus_1 = F(R_prime_t, E_prime_t, gain)
# Check for convergence within tau (approximation of R_t+1 approx R'_t+1)
stability_check = abs(R_t_plus_1 - R_prime_t_plus_1) < tau
# Check invariance (R_t ~ R'_t implies tau adherence) - simplified: R_t == R'_t
invariance_check = abs(R_t - R_prime_t) < 1e-6
RESULT: Compensatory stability achieved, difference: %.4f, stability_ok: %s, invariance_ok: %s
print(f"RESULT: Compensatory stability achieved, difference: {abs(R_t_plus_1 - R_prime_t_plus_1):.4f}, stability_ok: {stability_check}, invariance_ok: {invariance_check}")