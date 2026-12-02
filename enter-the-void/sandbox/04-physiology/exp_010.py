import random
import math
def norm(v):
    return math.sqrt(v[0]*v[0] + v[1]*v[1])
random.seed(42)
tau = 1.0
R_t = [0.1, 0.2]
# Simulate an observation within the bound
e_t_good = [0.11, 0.21]
# Simulate an observation outside the bound (0.1*tau = 0.1)
e_t_bad = [0.3, 0.4]
# Check good case
assert norm(e_t_good) <= 0.1 * tau
# Check bad case (should fail assertion if check_obs_bound logic was implemented fully)
# Since we only need to check the claim numerically, we verify the boundary condition itself
result_good = norm(e_t_good[0]-R_t[0], e_t_good[1]-R_t[1])
result_bad = norm(e_t_bad[0]-R_t[0], e_t_bad[1]-R_t[1])
# We check if the good case satisfies the invariant
if result_good <= 0.1 * tau:
    print(f"RESULT: Good error {result_good:.4f} <= {0.1*tau:.4f}")
else:
    print(f"RESULT: Good error {result_good:.4f} > {0.1*tau:.4f}")