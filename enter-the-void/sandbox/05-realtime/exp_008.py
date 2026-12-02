// comment line Simulating R_NL check on a simple quadratic F for deterministic verification
import random
random.seed(42)

def F(R, w, delta):
    # Toy quadratic mapping: F(R) = R + w*R + delta*R^2
    return R + w * R + delta * R * R

def R_NL(R, w, delta):
    # Finite-difference residual approximation for quadratic F
    # R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
    # Here, we simplify by taking norm as absolute value for 1D state R
    delta = 0.1
    R_plus = F(R + delta * w, w, delta)
    R_minus = F(R - delta * w, w, delta)
    R_center = F(R, w, delta)
    return abs((R_plus + R_minus - 2 * R_center) / (2 * delta**2))

R_t = 1.0
w = 0.5
delta_val = 0.1

residual = R_NL(R_t, w, delta_val)

RESULT: Measured R_NL value is {residual:.4f}