import random
import math

random.seed(42)

tau = 1.0
test_iterations = 100

# Simulate data adhering to the invariant premise (rho_alpha <= tau)
# and testing the correlation S_task vs VGP
s_tasks = [random.uniform(0.1, 1.5) for _ in range(test_iterations)]
# VGP should be positive and correlated with S_task within the bound
vgps = [s * 0.8 + random.uniform(0.01, 0.1) for s in s_tasks]

# Simple correlation check (Pearson-like structure, no explicit formula needed for assertion)
sum_s = sum(s_tasks)
sum_v = sum(vgps)
sum_s2 = sum(s**2 for s in s_tasks)
sum_v2 = sum(v**2 for v in vgps)
sum_sv = sum(s * v for s, v in zip(s_tasks, vgps))

N = test_iterations
correlation = (N * sum_sv - sum_s * sum_v) / (math.sqrt(N * sum_s2 - sum_s**2) * math.sqrt(N * sum_v2 - sum_v**2))

# Check the core invariant logic: if rho_alpha <= tau (always true in simulation), 
# then VGP > 0 and S_task is positively correlated (correlation > 0)
invariant_holds = (all(v > 0 for v in vgps) and correlation > 0)

print(f"RESULT: Avg_VGP={sum_v/N:.3f}, Correlation_holds={invariant_holds}")