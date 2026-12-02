import random
import math
random.seed(42)

def F(R, E, theta):
    # Toy generative mapping: simple affine plus small non-linearity
    return (R[0] * theta[0] + E[0] * theta[1] + 1.0) + 0.1 * R[1] * E[1]

R_t = [0.5, 0.2]
E_t = [0.1, 0.3]
theta_nominal = [2.0, 1.5]

# Test for H_BodyModel: Insensitivity of theta under R ≅ R'
# We simulate a perturbation on R_t that maintains observational equivalence
# R' is a slight variation of R_t
R_prime_t = [R_t[0] + 0.001, R_t[1]] 
E_prime_t = [E_t[0] + 0.001, E_t[1]] # Slight E variation too

# Calculate successors
R_t_plus_1 = F(R_t, E_t, theta_nominal)
R_prime_t_plus_1 = F(R_prime_t, E_prime_t, theta_nominal)

# Assert structural equivalence for this single step check (simplified)
assert abs(R_t_plus_1[0] - R_prime_t_plus_1[0]) < 1e-4

# Test theta sensitivity: check if a change in theta drastically alters R_{t+1}
theta_perturbed = [2.1, 1.5]
R_perturbed_t_plus_1 = F(R_t, E_t, theta_perturbed)

# Check difference when theta changes vs when R changes (should be larger)
diff_theta = abs(R_perturbed_t_plus_1[0] - R_t_plus_1[0])
diff_R = abs(R_t_plus_1[0] - R_prime_t_plus_1[0])

# H_BodyModel is supported if diff_theta > diff_R (i.e., R is robust to R perturbation)
result_check = "H_BodyModel supported" if diff_theta > diff_R else "H_BodyModel rejected"

print(f"RESULT: {result_check} diff_theta={diff_theta:.6f} diff_R={diff_R:.6f}")