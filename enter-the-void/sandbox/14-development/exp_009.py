import math
import random

random.seed(42)

# Toy state R (64 dims, focus on 0-7 Hardware)
R_t = [0.1] * 64
# Toy controllable input u (1 dim)
def F(R, u):
    # Simple state update dependent on u in hardware subset
    R_next = list(R)
    R_next[0] = R[0] + u * 0.1
    R_next[1] = R[1] + u * 0.05
    return R_next

# Test function for structural equivalence on hardware subset {0-7}
def is_equiv(R1, R2):
    for i in range(8):
        if abs(R1[i] - R2[i]) > 1e-6:
            return False
    return True

# Test I_BodyDistinguishability
u1 = 1.0
u2 = 2.0
R_t_1 = list(R_t)
R_t_2 = list(R_t)

R_t_1_plus_1 = F(R_t_1, u1)
R_t_2_plus_1 = F(R_t_2, u2)

distinguishable = not is_equiv(R_t_1_plus_1, R_t_2_plus_1)

RESULT: Initial body discovery requires demonstrating input-dependent state divergence R_{t+1} not_equiv R'_{t+1} True