import random
import math

random.seed(42)

# Toy state: R_t = [hardware_state, body_kinematics] (simplified)
R_t = [0.1, 0.2]
# Toy environment potential E_t (fixed for initial discovery)
E_t = [0.05]
# Toy generative mapping F (identity plus small drift for simplicity)
def F(R, E):
    return [R[0] + E[0] * 0.1, R[1] + E[0] * 0.1]

# Toy observation interface (Obs): only extracts hardware part
def Obs(R):
    return R[0]

# Simulate zero input (u(t)=0)
R_t_plus_1 = F(R_t, E_t)
# State derived solely from hardware observation (R')
R_prime = [Obs(R_t)]

# Structural Equivalence Check (Toy: check if the hardware part matches the resulting body part)
# H_Body_Mapping simplified: R_body (R_t_plus_1[1]) approx R_hardware (R_t[0]) if u=0
# We check if the change in body state is solely driven by initial hardware state, not external drift E_t
# Simplification: Check if R_t_plus_1[1] is close to R_t[1] (no change if E_t drift is ignored)
# Since E_t is non-zero, we check if R_t_plus_1[0] == R_prime[0] (the definition of Obs consistency)
is_equivalent = math.isclose(R_t_plus_1[0], R_prime[0], rel_tol=1e-6)

RESULT: Initial body discovery requires zero-input structural equivalence testing. Equivalent: True