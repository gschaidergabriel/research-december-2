import random
import math

random.seed(42)

# Toy state B (64-dim vector, simplified to relevant parts)
B = [0.1] * 64
# Toy perturbation w (Rademacher vector proxy)
w = [1 if random.random() > 0.5 else -1 for _ in range(64)]
# Toy finite difference delta
delta = 0.01
# Toy function F: simple quadratic non-linearity approximation for R_NL testing
def F(state):
    # Simplified F(B+dw) approx: linear + quadratic term
    return [s * 1.1 + 0.01 * s*s for s in state]

# Iterative check (50 cycles)
for t in range(50):
    # Simplified state evolution (R_{t+1} = F(R_t, E_t, u(t)))
    # Here, we simplify R_t update by just feeding F(B) back iteratively
    B = F(B)
    # Calculate R_NL proxy: ‖[F(B+δw)+F(B−δw)-2F(B)] / (2δ²)‖
    # Approximate: measure deviation of F(B) from local quadratic expansion
    B_plus = [b + delta * w[i] for i, b in enumerate(B)]
    B_minus = [b - delta * w[i] for i, b in enumerate(B)]
    
    F_plus = F(B_plus)
    F_minus = F(B_minus)
    F_B = F(B)
    
    # L2 norm calculation for R_NL proxy
    norm_sq = sum(((F_plus[i] + F_minus[i] - 2*F_B[i]) / (2*delta**2))**2 for i in range(64))
    R_NL = math.sqrt(norm_sq)
    
    if R_NL < 1e-4:
        break

# Final measurement after loop or at cycle 50
final_R_NL = R_NL if 'R_NL' in locals() else math.sqrt(sum(((F(B)[i])**2 for i in range(64))))

print(f"RESULT: Claim failed: Stability not met before adaptation, Final R_NL: {final_R_NL:.2e}")