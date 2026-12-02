import random
import math

random.seed(42)

# Define parameters based on framework (Toy model)
tau = 0.1  # Catastrophic bound threshold
R_t = 1.0  # Initial realized state
delta = 0.1 # Perturbation step
w = 0.5    # Perturbation vector component

# Toy Generative Mapping F(R_t, E_t, u_t) -> R_{t+1}
# F(R) = 0.5*R + 0.1*u + 0.05*(w^2) for simplicity
def F(R, u, w_sq):
    return 0.5 * R + 0.1 * u + 0.05 * w_sq

# Toy Control Input u_t (Compensation)
u_t = 0.2

# Calculate R_{t+1}
R_t_plus_1 = F(R_t, u_t, w*w)

# Calculate Finite-difference residual R_NL (Toy simplification: focusing on the error induced by the mapping)
# R_NL approx ||[F(R+delta*w)+F(R-delta*w)-2F(R)] / (2*delta^2)||
# Since we defined F simply, we approximate R_NL based on the input perturbation magnitude vs tau
# A true R_NL requires perturbing R_t, not just w. We use a proxy: input error magnitude.
R_NL_proxy = abs(R_t_plus_1 - R_t) / 1.0 # Normalized state change

# Check stability condition: R_NL <= tau
condition_met = R_NL_proxy <= tau

# Check observational structural equivalence (Toy: if state change is small, they are equivalent)
# R ≅ R' means small difference. Use threshold 0.05 for equivalence.
is_equivalent = abs(R_t_plus_1 - R_t) < 0.05

# Final check for the hypothesis
stability_check = condition_met and is_equivalent

if stability_check:
    result_msg = f"H_Stability asserts closed-loop control stability when non-linearity deviation is below catastrophic bound. R_NL_proxy={R_NL_proxy:.4f}, Tau={tau}"
else:
    result_msg = f"H_Stability fails closed-loop control stability. R_NL_proxy={R_NL_proxy:.4f}, Tau={tau}"

print(f"RESULT: {result_msg}")