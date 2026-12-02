// The claim links R_NL to H_norm for structural equivalence (R_t ≅ R'_t implies R_{t+1} ≅ R'_{t+1}). We simulate a simple nonlinear F and check the bound.
import math, random
random.seed(42)
def calculate_R_NL(B, w, delta):
    F = lambda x: x * x  # Simple nonlinearity Q(w,w) = x^2
    return abs((F(B + delta*w) + F(B - delta*w) - 2*F(B)) / (2*delta**2))

def calculate_H_norm(E_t, K):
    # Toy H_norm assuming uniform distribution for simplicity in constraint checking
    return 1.0 if K > 1 else 0.0

B, w, delta = 1.0, 0.5, 0.1
E_t, K = 0.5, 4
R_NL = calculate_R_NL(B, w, delta)
H_norm = calculate_H_norm(E_t, K)
threshold = 0.1 * H_norm
condition = R_NL <= threshold
result_val = f"{R_NL:.4f}, {H_norm:.4f}, {threshold:.4f}, {condition}"
print(f"RESULT: {result_val}")