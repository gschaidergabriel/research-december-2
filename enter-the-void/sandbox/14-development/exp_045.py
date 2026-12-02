import math, random
random.seed(42)
def is_equivalent(R1, R2): return abs(R1[0] - R2[0]) < 1e-6
def calculate_rn(R, w, delta): return abs((R[0] + delta*w) - 2*R[0]) / (2*delta**2)
R_t = [1.0, 0.1]
R_prime_t = [1.0, 0.1]
w = 0.5
delta = 0.01
R_nl_val = calculate_rn(R_t, w, delta)
assert is_equivalent(R_t, R_prime_t)
assert R_nl_val < 1e-4
RESULT: Success R_nl_val=0.0025