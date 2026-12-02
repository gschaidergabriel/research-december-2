// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters
R_t = [0.1, 0.2]
w = [0.01, 0.02]
delta = 0.01
epsilon_NL = 0.05

# Toy F: A simple non-affine mapping F(R) = R + 0.1 * R[0] * R[1]
def F(R):
    return [R[0] + 0.1 * R[0] * R[1], R[1] + 0.1 * R[0] * R[1]]

# Helper for norm squared (approximation of Euclidean norm)
def norm_sq(v):
    return v[0]**2 + v[1]**2

# Calculate F(R_t + delta*w)
R_plus_dw = [R_t[i] + delta * w[i] for i in range(2)]
F_plus_dw = F(R_plus_dw)

# Calculate F(R_t - delta*w)
R_minus_dw = [R_t[i] - delta * w[i] for i in range(2)]
F_minus_dw = F(R_minus_dw)

# Calculate F(R_t)
F_t = F(R_t)

# Numerator components
num_i = F_plus_dw[i] + F_minus_dw[i] - 2 * F_t[i]
# Denominator scaling
scale = 2 * delta**2

# Calculate R_NL (using norm, not squared norm)
R_NL_val = math.sqrt(sum((num_i / scale)**2 for i in range(2)))

# Check hypothesis
is_nonlinear = R_NL_val > epsilon_NL

# Output result format
print(f"RESULT: NL struc {R_NL_val:.6f} {is_nonlinear}")