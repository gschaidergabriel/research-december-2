import random
import math

random.seed(42)

# Toy parameters for 1D system
R_t = 10.0
R_prime_t = 10.0
E_t = 5.0
w = 0.5
delta = 0.1

# Toy generative function F(B) = B + w*B^2 (Nonlinear)
def F(B):
    return B + w * B**2

# Toy observation structure (assuming R=R' implies structural equivalence)
def is_equivalent(R1, R2):
    return abs(R1 - R2) < 1e-6

# Calculate R_NL (using the formula: ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||)
B = R_t
R_NL_val = abs((F(B + delta*w) + F(B - delta*w) - 2 * F(B)) / (2 * delta**2))

# Calculate H_norm (Toy normalized entropy, assume K=2 states, log2(2)=1)
H_norm_val = 0.5 # Toy value < 1

# Check hypothesis condition: R_NL <= 0.1 * H_norm
condition_met = R_NL_val <= 0.1 * H_norm_val

# Simulate R_{t+1} and R'_{t+1} using the same inputs
R_t_plus_1 = F(R_t)
R_prime_t_plus_1 = F(R_prime_t)

# Check conclusion: R_{t+1} ≅ R'_{t+1}
conclusion_holds = is_equivalent(R_t_plus_1, R_prime_t_plus_1)

# Check implication
implication_holds = condition_met and conclusion_holds

# Print result as required
print(f"RESULT: R_NL={R_NL_val:.4f}, H_norm={H_norm_val:.4f}, Implication Holds={implication_holds}")