import random
import math
random.seed(42)

def F(R, E, u):
    # Toy non-linear mapping: R_next = R*u + E*R^2 + 0.1*u
    return R * u + E * R**2 + 0.1 * u

def R_NL(R, u, delta):
    # Toy finite difference residual calculation for F(R)=R*u + E*R^2 + 0.1*u
    # Simplified: uses perturbation around R
    R_plus = F(R + delta, 1.0, u)
    R_minus = F(R - delta, 1.0, u)
    return abs((R_plus + R_minus - 2 * F(R, 1.0, u)) / (2 * delta**2))

R_t = 1.5
E_t = 1.0
u_t = 0.5
delta = 0.01

residual = R_NL(R_t, u_t, delta)

assert residual < 0.02
print(f"RESULT: {residual:.6f} passed check")