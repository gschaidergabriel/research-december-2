import math
import random

random.seed(42)

# Toy state and generative mapping F: R -> R'
def F(R, E, u):
    # Simple state update incorporating proprioception (R[0])
    new_R = [R[0] + E[0] + u[0], R[1] + E[1]]
    return new_R

# Toy observational interface Obs: reads first component (proprioception)
def Obs(R):
    return R[0]

# Observational Structural Equivalence Check (Toy: R_t = R'_t implies Obs(R_t) = Obs(R'_t))
def R_cong_R_prime(R, R_prime):
    return R == R_prime and Obs(R) == Obs(R_prime)

# Local Motor Perturbation Test (10% torque deviation on input u)
def check_stability(R, E, u_base):
    u_pert = [u_base[0] * 1.1, u_base[1]]
    R_stable = F(R, E, u_base) == F(R, E, u_pert)
    return R_stable

# Simulation loop: Test H_BodyModel implication
R_t = [10.0, 5.0]
E_t = [0.1, 0.05]
u_base = [0.5, 0.1]
R_prime_t = [10.0, 5.0] # Structurally equivalent to R_t

# Test 1: Observational Equivalence holds
obs_check = R_cong_R_prime(R_t, R_prime_t)

# Test 2: Stability check (Body Discovery function logic)
stability_check = check_stability(R_t, E_t, u_base)

# The hypothesis requires structural equivalence implies functional equivalence wrt proprioception
# In this toy model, R_t=R'_t ensures Obs(R_t)=Obs(R'_t) and F(R_t)=F(R'_t) for the same E_t, u_t.
# We simulate the invariant check based on stability.
is_stable = stability_check

result_msg = "BodyModel initialized based on Obs equivalence under perturbation"
result = f"RESULT: {result_msg} Stability:{is_stable} ObsMatch:{obs_check}"
print(result)