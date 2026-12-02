import random
import math

random.seed(42)

# Toy implementation: F(R) = 0.5*R + 0.1*w (affine, R_NL=0)
def F(R, w):
    return 0.5 * R + 0.1 * w

# Toy Observables (Simple norm of state vector)
def Obs(R):
    return math.sqrt(sum(x*x for x in R))

# Toy Structural Equivalence (Observed states are close)
def is_equivalent(R1, R2, tol=0.01):
    return math.sqrt(sum((r1-r2)**2 for r1, r2 in zip(R1, R2))) < tol

# Toy Entropy (Uniform over K=2 states)
def H_norm(E):
    return 1.0 # Maximum normalized entropy

# Toy Non-linearity residual (Zero for this affine F)
def R_NL(R, w, delta):
    return 0.0

# Simulation
R_t = [10.0]
R_prime_t = [10.005] # Initially equivalent
E_t = [0.5]
delta = 0.1
w = [1.0]

# Check premises
premise1 = is_equivalent(R_t, R_prime_t)
premise2 = R_NL(R_t, w, delta) <= 0.1 * H_norm(E_t)

# Calculate next states
R_t_plus_1 = F(R_t[0], w[0])
R_prime_t_plus_1 = F(R_prime_t[0], w[0])

# Check conclusion
conclusion = is_equivalent([R_t_plus_1], [R_prime_t_plus_1])

if premise1 and premise2 and conclusion:
    result_val = 1
else:
    result_val = 0

print(f"RESULT: Hypothesis H_ConvergentStability is a structural claim about R_{t+1} with stability score {result_val}")