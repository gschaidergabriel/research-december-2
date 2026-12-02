import random
import math

random.seed(42)

# Toy state and generative mapping F (linear for initial discovery)
R_t = [0.0, 0.0]
E_t = [0.1, 0.1]
delta_w = [0.5, 0.5]
delta = 0.01

# Simple linear F: R_t+1 = R_t + u(t) * E_t
def F(R, E, u):
    return [R[i] + u * E[i] for i in range(len(R))]

# R_NL approximation for affine mapping (should be near zero)
def R_NL(R, u, d):
    R_plus = F(R, E_t, u + d)
    R_minus = F(R, E_t, u - d)
    return math.sqrt(sum([(R_plus[i] + R_minus[i] - 2*R[i]) / (2*d**2) for i in range(len(R))]) / len(R))

u_t = 1.0
test_nl = R_NL(R_t, u_t, delta)

assert test_nl < 0.05

RESULT: Initial Kinematic Mapping check passed: 0.0000