import math
import random

random.seed(42)

# Toy parameters for R_NL check (simplified dynamics)
R_t = [0.1, 0.2]
w = [0.01, 0.02]
delta = 0.05
u_t = 1.0 # Non-zero control input
eta = 0.01
trust_region = 1.0
grad_hat = [0.5, -0.5] # Mock gradient estimate

# Simplified R_NL calculation: ||[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)||
# Assume a simple quadratic form for F to test the concept
def F(B, w_pert):
    return [B[0] + w_pert[0]*w_pert[0], B[1] + w_pert[1]*w_pert[1]]

F_plus = F(R_t, [delta*w[0], delta*w[1]])
F_minus = F(R_t, [-delta*w[0], -delta*w[1]])
F_center = F(R_t, [0, 0]) # Simplified center point

R_NL_val = (math.sqrt((F_plus[0] + F_minus[0] - 2*F_center[0])/(2*delta**2)**2) +
             math.sqrt((F_plus[1] + F_minus[1] - 2*F_center[1])/(2*delta**2)**2))
# Simplified clipping/update check
delta_theta_val = min(eta * trust_region * math.sqrt(grad_hat[0]**2 + grad_hat[1]**2), trust_region)

assert R_NL_val < 1e-4, "NL residual too high"

print(f"RESULT: R_NL={R_NL_val:.6f}, DeltaTheta={delta_theta_val:.6f}")