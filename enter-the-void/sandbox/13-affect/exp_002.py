// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters reflecting the threshold claim
tau = 0.5
lambda_val = 1.0
VGP_threshold = 0.05
rho_alpha_threshold = 0.1

# Simulate states/costs (deterministic for test)
R_t = 1.0
E_t = 0.5
Cost_explore = 0.2
VGP_gain = 0.12
rho_alpha_explore = 0.3 # Within tau
rho_alpha_rest = 0.2 # Within tau

# Check the core hypothesis condition: VGP / (Cost + lambda*rho_alpha) > 0
exploration_return = VGP_gain / (Cost_explore + lambda_val * rho_alpha_explore)

# Check invariant condition: If VGP < 0.05 AND rho_alpha > 0.1, then u_rest (i.e., NOT explore)
invariant_triggered = (VGP_gain < VGP_threshold) and (rho_alpha_explore > rho_alpha_threshold)

if exploration_return > 0.0 and not invariant_triggered:
    result_value = exploration_return
    print(f"RESULT: {result_value:.4f}")
else:
    # This branch tests when exploration is not optimal or invariant holds (forcing rest)
    result_value = 0.0
    print(f"RESULT: {result_value:.4f}")