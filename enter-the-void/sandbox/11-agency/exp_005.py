import random
import math

random.seed(42)

tau = 0.05
threshold_err = 0.1

# Toy implementation: F is non-linear if error > threshold_err
# Assume rho_alpha is a function of error and policy adherence
def calculate_rho_alpha(error, policy_adherence):
    if error > threshold_err:
        return 0.10 + (error - threshold_err) * 10
    return 0.01 + policy_adherence * 0.03

# Simulate a state sequence
error_series = [0.05, 0.11, 0.08, 0.15]
adherence_series = [0.8, 0.5, 0.9, 0.2]
time_steps = len(error_series)

all_compliant = True
for t in range(time_steps):
    rho = calculate_rho_alpha(error_series[t], adherence_series[t])
    if rho > tau:
        all_compliant = False
        break

result_rho = calculate_rho_alpha(error_series[1], adherence_series[1])

print(f"RESULT: Compliant={all_compliant}, Measured_Rho={result_rho:.6f}")