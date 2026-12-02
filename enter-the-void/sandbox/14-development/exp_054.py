import math, random
random.seed(42)
def F(R, E, theta): return (R[0] + E[0] * theta[0]) % 10.0
def R_NL(B, w, delta): return abs((F(B+delta*w, E, theta) + F(B-delta*w, E, theta) - 2*F(B, E, theta)) / (2*delta**2))
R_t = [1.0, 0.1]
E_t = [0.5, 0.2]
theta = [1.0, 0.0]
delta = 0.1
w = [0.1, 0.0]
h_body = R_NL(R_t, w, delta)
assert h_body < 0.05
result_str = f"RESULT: {h_body:.6f}"
print(result_str)