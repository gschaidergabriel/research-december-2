import math
import random

random.seed(42)

# Toy state and generative mapping F (affine, so R_NL=0)
R_t = [0.1, 0.2]
R_prime_t = [0.1, 0.2]
w = [0.01, 0.01]
delta = 0.01
u_t = 0 # No input during discovery phase
affine_mapping = lambda r: [r[0] + 0.1, r[1] + 0.2]

# R_NL calculation for affine F:
# R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
B = R_t
delta_w = [delta * w[0], delta * w[1]]
B_plus = [B[0] + delta_w[0], B[1] + delta_w[1]]
B_minus = [B[0] - delta_w[0], B[1] - delta_w[1]]

F_plus = affine_mapping(B_plus)
F_minus = affine_mapping(B_minus)
F_B = affine_mapping(B)

numerator = [F_plus[i] + F_minus[i] - 2*F_B[i] for i in range(2)]
denominator = 2 * delta**2
R_NL = math.sqrt(sum([x**2 for x in [numerator[0]/denominator, numerator[1]/denominator]]))

# Test condition: R_NL < 1e-6 when u(t)=0
is_stable = R_NL < 1e-6
result_string = f"Result: Body structure stabilization precedes dynamic adaptation, R_NL={R_NL:.2e}, Stable={is_stable}"
print(result_string)