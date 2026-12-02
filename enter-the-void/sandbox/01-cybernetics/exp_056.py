import math
import random

random.seed(42)

tau = 1.0
decay = 0.85
delta = 0.01
w_perturb = 1.0

def F(x):
    return 0.5 * x + 0.3 * x * x + 0.1

def nonlinearity_residual(B):
    n = 500
    s = sum(F(B + random.gauss(0, 0.1)) for _ in range(n))
    return s / n - F(B)

def finite_diff_residual(B):
    return abs((F(B + delta * w_perturb) + F(B - delta * w_perturb) - 2 * F(B)) / (2 * delta * delta))

R = 0.5
osc = 0
comp = 0

for _ in range(100):
    E_F = nonlinearity_residual(R)
    if E_F > 0.05:
        osc += 1
    else:
        R_NL = finite_diff_residual(R)
        if R_NL < tau * decay:
            comp += 1
    R = F(R)

L = abs(R - 0.5)
print(f"RESULT: oscillating={osc} compensating={comp} final_L={L:.4f} tau={tau} decay={decay}")