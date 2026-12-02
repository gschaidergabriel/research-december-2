import math
import random

random.seed(42)

# Toy parameters mirroring framework complexity
delta = 0.1
w = [1.0, 0.0]
B = [1.0, 1.0]
# Simple quadratic non-linear map F(B) = B + w*B + 0.1*(w*B)^2
# F(B+dw) approx F(B) + d(w)F'(B) + 0.5 d^2(w)F''(B)
def F(x):
    return [x[0] + w[0]*x[0] + 0.1*(w[0]*x[0])**2,
            x[1] + w[1]*x[1] + 0.1*(w[1]*x[1])**2]

# Calculate R_NL = ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
B_plus = [B[i] + delta * w[i] for i in range(2)]
B_minus = [B[i] - delta * w[i] for i in range(2)]

F_plus = F(B_plus)
F_minus = F(B_minus)
F_B = F(B)

numerator = [F_plus[i] + F_minus[i] - 2*F_B[i] for i in range(2)]
denominator = 2 * delta**2

R_NL_val = math.sqrt(sum((n / denominator)**2 for n in numerator))

# Toy constraint check: If R_NL > 0.05, assume L > tau (simplified)
tau_threshold = 0.05
L_greater_tau = R_NL_val > tau_threshold

print(f"RESULT: R_NL={R_NL_val:.6f}, L_greater_tau={L_greater_tau}")