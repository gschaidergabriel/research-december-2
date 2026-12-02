import random
import math

# Seed for determinism
random.seed(42)

# Toy parameters reflecting the claim thresholds
TAU = 0.5  # Catastrophic bound threshold
R_NL_THRESHOLD = 1e-4

# Toy state B, perturbation w, step size delta
B = [1.0, 2.0]
w = [0.1, -0.1]
delta = 0.01

# Toy generative function F(B) = A*B + Q(w,w) + b (for testing R_NL)
# Simplification: F(B) = B + 0.1*w (linear part) + 0.001 (constant)
def F(b):
    return [b[i] + 0.1 * w[i] + 0.001 for i in range(len(b))]

# Toy R_NL calculation: ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
def calculate_R_NL(B, w, delta):
    B_plus = [B[i] + delta * w[i] for i in range(len(B))]
    B_minus = [B[i] - delta * w[i] for i in range(len(B))]
    F_plus = [F(B_plus)[i] for i in range(len(B))]
    F_minus = [F(B_minus)[i] for i in range(len(B))]
    F_B = [F(B)[i] for i in range(len(B))]
    
    diffs = [(F_plus[i] + F_minus[i] - 2 * F_B[i]) for i in range(len(B))]
    
    # L2 norm calculation
    norm_sq = sum(d*d for d in diffs)
    norm = math.sqrt(norm_sq)
    
    # Scaling factor
    return norm / (2 * delta**2)

# Toy rho_alpha calculation (simple compliance check based on TAU)
def check_rho_alpha(L_toy):
    # Assume L_toy is the expected loss and check compliance against TAU
    return L_toy <= TAU

# Toy values that satisfy the hypothesis
toy_R_NL = calculate_R_NL(B, w, delta)
toy_L = 0.2 # Satisfies L <= TAU=0.5

is_R_NL_ok = toy_R_NL < R_NL_THRESHOLD
is_rho_ok = check_rho_alpha(toy_L)

result_str = f"R_NL={toy_R_NL:.6e} rho_alpha={toy_L:.2f} Compliance={(is_R_NL_ok and is_rho_ok)}"
print(f"RESULT: {result_str}")