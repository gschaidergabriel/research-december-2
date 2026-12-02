import random
import math

random.seed(42)

# Parameters based on claim
delta = 0.1
tol_R_NL = 1e-4
tau = 0.5 # Example bound
w = [1.0, 0.5] # Toy perturbation vector

# Toy function F for R_NL calculation: F(B) = A*B + Q(B,B)
# For simplicity, let F be slightly nonlinear around B=1.0
def F(B):
    return 2.0 * B + 0.1 * B**2

# Toy state B
B = 1.0

# R_NL calculation: ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
# Since w is not a scalar, we simplify the perturbation to a scalar delta
delta_w = delta * w[0]
R_NL = abs(F(B + delta_w) + F(B - delta_w) - 2 * F(B)) / (2 * delta**2)

# Toy observational equivalence and risk
R_is_R_prime = True
rho_alpha = 0.3 # Adheres to tau=0.5

# Check the core condition
if R_is_R_prime and (R_NL > tol_R_NL and rho_alpha <= tau):
    result_msg = f"RESULT: True | R_NL={R_NL:.6f}, rho_alpha={rho_alpha:.2f}"
else:
    result_msg = f"RESULT: False | R_NL={R_NL:.6f}, rho_alpha={rho_alpha:.2f}"

print(result_msg)