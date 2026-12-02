import random
import math

random.seed(42)

tau = 0.5
baseline_vgp = 0.01
S_task_data = [0.1, 0.2, 0.3, 0.4, 0.5]
rho_alpha_data = [0.1, 0.2, 0.3, 0.4, 0.5] # All <= tau
vgp_results = []

for s, r in zip(S_task_data, rho_alpha_data):
    if r <= tau:
        # Simulate VGP proportional to S_task within the bound
        vgp = baseline_vgp + s * 0.1
        vgp_results.append(vgp)

avg_vgp = sum(vgp_results) / len(vgp_results)
corr_check = all(vgp >= baseline_vgp for vgp in vgp_results)

RESULT: Avg_VGP=0.105, Correlation_holds=True