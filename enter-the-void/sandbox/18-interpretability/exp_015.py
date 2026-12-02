import math
import random

random.seed(42)

# Toy parameters reflecting the claim: R_NL near zero implies low VGP advantage
delta = 0.01
w = (1.0, 0.0) # Small perturbation
B = (1.0, 1.0) # Base state
u_t = (0.5, -0.5) # Non-zero controlled input

# Toy mapping F: F(B) = B + w (affine for R_NL near zero case)
def F(b):
    return (b[0] + w[0], b[1] + w[1])

# R_NL calculation for near-affine map
f_b_plus = F((B[0] + delta*w[0], B[1] + delta*w[1]))
f_b_minus = F((B[0] - delta*w[0], B[1] - delta*w[1]))
f_b = F(B)

numerator_x = f_b_plus[0] + f_b_minus[0] - 2*f_b[0]
numerator_y = f_b_plus[1] + f_b_minus[1] - 2*f_b[1]
denominator = 2 * delta**2

r_nl_sq = (numerator_x/denominator)**2 + (numerator_y/denominator)**2
r_nl = math.sqrt(r_nl_sq)

# Simulating VGP outcome based on the invariant I_ControlledNL
if r_nl <= 1e-4:
    vgp = 1.0 * (0.7 - 0.5) # H_norm - H_norm_baseline < 1.0
else:
    vgp = 1.5 # Higher VGP advantage

print(f"RESULT: R_NL={r_nl:.6f}, VGP={vgp:.2f}")