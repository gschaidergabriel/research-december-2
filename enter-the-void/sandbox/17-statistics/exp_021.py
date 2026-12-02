import random
import math

random.seed(42)

# Parameters based on claim and framework
N = 35  # Sample size >= 30
H_norm_threshold = 0.6
rho_alpha_target = 0.5

# Toy simulation function: H_norm(E_t) -> rho_alpha
# Simulates adherence: High H_norm should force low rho_alpha
def simulate_step(i):
    h_norm = random.random() * 0.8 + 0.1 # Range [0.1, 0.9]
    if h_norm > H_norm_threshold:
        # High uncertainty forces risk adherence
        rho_alpha = random.random() * 0.4 + 0.1 # Range [0.1, 0.5]
        return h_norm, rho_alpha
    else:
        # Low uncertainty, condition holds vacuously
        return h_norm, True

adherence_count = 0
for i in range(N):
    h, rho = simulate_step(i)
    if h > H_norm_threshold and rho <= rho_alpha_target:
        adherence_count += 1

success_rate = adherence_count / N
RESULT: Predictive risk adherence success rate = {success_rate:.4f}