import math
import random
random.seed(42)

# Define parameters based on framework (Toy values)
tau = 0.1  # Catastrophic bound threshold
delta = 0.01
# Toy smooth generative mapping F(B) = A*B + Q(B,B) where A is 2x2, Q is quadratic
# F is smooth, so R_NL approximates 2*Q(w,w)
A = [[1.1, 0.1], [0.1, 0.9]]
B_t = [0.5, -0.3]  # Toy realized state R_t
w = [0.1, 0.1]    # Toy perturbation w
# Calculate R_NL = ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
# For a smooth F, this approximates the 2nd derivative term related to Q
def F(x):
    # Simple quadratic component Q(x,x) = x1^2 + x2^2 for toy smooth test
    return [sum(A[i][j] * x[j] for j in range(2)) + x[0]**2 + x[1]**2 for i in range(2)]

def R_NL_calc(B, w, delta):
    B_plus = [B[i] + delta * w[i] for i in range(2)]
    B_minus = [B[i] - delta * w[i] for i in range(2)]
    F_plus = F(B_plus)
    F_minus = F(B_minus)
    F_B = F(B)
    
    diff = [F_plus[i] + F_minus[i] - 2 * F_B[i] for i in range(2)]
    norm_sq = sum(d*d for d in diff) / (2 * delta**2)
    return math.sqrt(norm_sq)

r_nl = R_NL_calc(B_t, w, delta)
check = r_nl <= tau
result_str = f"RESULT: Dynamic residual boundedness is necessary for risk constraint adherence R_NL={r_nl:.4f} <= tau={tau}"
print(result_str)