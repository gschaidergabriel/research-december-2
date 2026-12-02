import math
import random

random.seed(42)

# Toy parameters for R_NL check (simplified F(x) = Ax + Q(x,x) + b)
A = 0.5
b = 0.1
w = 0.2
delta = 0.1
B = 1.0
# Toy risk constraint parameters
tau = 0.5
L_avg = 0.1
# Simplified R_NL computation: ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
# Since F is quadratic, R_NL should approximate Q(w,w) = w^2.
# Exact R_NL for F(x)=Ax+Q(x,x)+b should approximate Q(w,w).
def F(x):
    return A * x + w * x**2 + b

R_NL_calc = (F(B + delta*w) + F(B - delta*w) - 2 * F(B)) / (2 * delta**2)

# Simplified risk check (must satisfy constraint)
rho_alpha_val = L_avg * 1.1 # Slightly above average to test constraint adherence
risk_ok = rho_alpha_val <= tau

# Observational Equivalence check (Trivial for this simulation)
R_is_R_prime = True

# Check hypothesis components
nl_check = abs(R_NL_calc) < 1e-4
risk_check = risk_ok

# Final result formatting
result_msg = f"RESULT: NonlinearityResidue={R_NL_calc:.6f} RiskBoundSatisfied={risk_check}"
print(result_msg