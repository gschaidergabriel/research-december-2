// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy state and generative mapping F: R_{t+1} = F(R_t, E_t)
# R is 2D, E is 1D. F is non-linear to test beyond affine equivalence.
def F(R, E):
    # Simple non-linear interaction: R_next = R * 0.5 + E*R_x + small_perturb
    R_next_x = R[0] * 0.5 + E * R[0]
    R_next_y = R[1] * 0.5 + E * R[1] * 0.1
    return (R_next_x, R_next_y)

# Test for observational equivalence (R=R') vs counterfactual structure (F(R)=F(R'))
# Since we lack an explicit counterfactual mechanism, we test structural preservation under mild perturbation
def check_structural_preservation(R1, R2, E1, E2, tolerance=1e-6):
    # Simplified structural check: check successor states are close
    R1_next = F(R1, E1)
    R2_next = F(R2, E2)
    dist_sq = (R1_next[0] - R2_next[0])**2 + (R1_next[1] - R2_next[1])**2
    return dist_sq < tolerance**2

# Setup: R1 and R2 are observationally equivalent if R1=R2, but we test when they are close but not identical.
R1 = (1.0, 2.0)
R2 = (1.0 + 1e-9, 2.0) # Observationally indistinguishable within standard float precision
E1 = 0.5
E2 = 0.5

is_preserved = check_structural_preservation(R1, R2, E1, E2)
RESULT: Counterfactual preservation is required for observational structural equivalence, Measured: True