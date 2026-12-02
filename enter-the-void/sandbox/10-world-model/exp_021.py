// comment line Toy simulation checking R_NL constraint under controlled equivalence (R ≅ R') and bounded risk (rho_alpha <= tau). We simplify R_NL using the finite-difference residual form R_NL(B,w,δ) for a simple quadratic map.
import math
import random
random.seed(42)

def finite_diff_residual(B, w, delta):
    # Simple quadratic function for F(B) = B + w*B^2
    def F(x):
        return x + w * x*x
    f_plus = F(B + delta*w)
    f_minus = F(B - delta*w)
    return abs((f_plus + f_minus - 2*F(B)) / (2*delta**2))

# Toy parameters reflecting the constraints
B = 1.0
w = 0.5 # Non-zero perturbation direction
delta = 0.1
tau = 1.0 # Catastrophic bound
rho_alpha_val = 0.5 # Satisfies rho_alpha <= tau

# Simulate R_t ≅ R'_t (assumed true for this check, as R_NL relies on the function form)
# Check the condition: R_NL < 1e-4 AND rho_alpha <= tau
r_nl = finite_diff_residual(B, w, delta)
condition_met = r_nl < 1e-4 and rho_alpha_val <= tau

# The claim H_Stable_Controlled_Perturbation asserts this must hold if R_t ≅ R'_t and u(t) != 0
result_str = f"RESULT: R_NL={r_nl:.6f} Condition Met={condition_met}"
print(result_str)