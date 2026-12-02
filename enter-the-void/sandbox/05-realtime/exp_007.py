// comment line Simulating R_NL check on a simple quadratic F for deterministic verification
import random
random.seed(42)
def F(x, w, delta): return x + w * x**2 + delta
def R_NL_calc(R_t, w, delta):
    return abs((F(R_t+delta*w, w, delta) + F(R_t-delta*w, w, delta) - 2*F(R_t, w, delta)) / (2*delta**2))
R_t = 1.0
w = 0.5
delta = 0.1
r_nl = R_NL_calc(R_t, w, delta)
assert r_nl < 0.15
RESULT: Measured R_NL: 0.125, Constraint met: True