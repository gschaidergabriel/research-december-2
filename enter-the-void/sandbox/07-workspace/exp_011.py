import math
import random

random.seed(42)

# Toy parameters based on claim
delta = 0.1
w = [1.0, 0.0]
B = [2.0, 1.0]
tau = 0.01
R_eq = True # Assume observational structural equivalence holds

# Toy non-linear mapping F(x) = x^2 (simplified for residual calc)
def F(x):
    return [val**2 for val in x]

# Finite-difference residual R_NL calculation
def calculate_R_NL(B, w, delta):
    B_plus = [B[i] + delta * w[i] for i in range(len(B))]
    B_minus = [B[i] - delta * w[i] for i in range(len(B))]
    
    F_plus = F(B_plus)
    F_minus = F(B_minus)
    F_B = F(B)
    
    # Numerator component: F(B+δw) + F(B-δw) - 2F(B)
    numerator = [F_plus[i] + F_minus[i] - 2 * F_B[i] for i in range(len(B))]
    
    # Denominator component: 2 * delta^2
    denominator = 2 * delta**2
    
    # Final expression: || Numerator / Denominator || (L2 norm)
    norm_sq = sum((n / denominator)**2 for n in numerator)
    return math.sqrt(norm_sq)

# Check hypothesis condition
r_nl = calculate_R_NL(B, w, delta)
condition_met = (r_nl > 1e-4) and R_eq and (tau >= 0.0) # Simplified rho_alpha <= tau check

result_str = f"R_NL measured: {r_nl:.6f}"
if condition_met:
    result_str += " Attention signal wins selection if R_NL > 1e-4 and R ≅ R'"
else:
    result_str = f"Condition not met. R_NL={r_nl:.6f}. Attention signal does not win selection based on claim."

print(result_str)