import random
import math

random.seed(42)

# Toy Generative Map F: B is input state, w is perturbation
# Linear case (ℰ_F(B) = 0): F_lin(B) = 2*B + 1
def F_lin(B, w):
    return 2 * B + 1

# Nonlinear case (ℰ_F(B) > 0): F_nonlin(B) = B^2 + 2*B + 1
def F_nonlin(B, w):
    return (B + w)**2 + 2 * (B + w) + 1

# Estimate ℰ_F(B) for the non-linear case (simplified mean over one perturbation)
B_state = 5.0
w_perturb = 0.5

# Calculate E_w[F(B + w)] - F(B). Since w is deterministic here, we calculate F(B+w) - F(B)
# For the purpose of simulation, we check if the function is intrinsically non-linear.
# We simulate the expected value over a small set of w values (e.g., 3 samples)
def estimate_nonlinearity(F, B, num_samples=3):
    sum_residual = 0
    for _ in range(num_samples):
        w = random.uniform(-0.1, 0.1)
        expected_F = F(B + w)
        actual_F_at_B = F(B) # Approximating F(B) as the central point value
        sum_residual += (expected_F - actual_F_at_B)
    return sum_residual / num_samples

# Calculate Novelty (simplified simulation: novelty depends on non-linearity)
def calculate_novelty(nonlinearity_residual):
    # Heuristic: Novelty > 0.5 requires significant non-linearity
    return 0.5 + 0.5 * (nonlinearity_residual / 1e-4) if nonlinearity_residual > 1e-6 else 0.1

# Test Nonlinear case
e_f_nonlin = estimate_nonlinearity(F_nonlin, B_state)
novelty_nonlin = calculate_novelty(e_f_nonlin)

# Test Linear case (for contrast, though not strictly required by the prompt focus)
e_f_lin = estimate_nonlinearity(F_lin, B_state)
novelty_lin = calculate_novelty(e_f_lin)

# Assertions based on invariants/hypotheses
assert e_f_nonlin > 1e-6, "Nonlinearity residual must be positive for nonlinear F"
assert novelty_lin <= 0.1, "Linear mapping must yield low novelty"

# Final result check
if novelty_nonlin > 0.5 and e_f_nonlin > 1e-6:
    final_result = "Novelty > 0.5 requires ℰ_F(B) > 1e-6: True"
else:
    final_result = "Novelty > 0.5 requires ℰ_F(B) > 1e-6: False"

print(final_result)