import random
import math

random.seed(42)

# Toy parameters
delta = 0.1
w = [1.0, 0.0]
r_t = [0.5, 0.5]
threshold = 1e-4

# Function to calculate R_NL (toy implementation for a quadratic residual)
def r_nl(r, w, delta):
    # Simplified: ||[F(R+dw)+F(R-dw)-2F(R)] / (2*delta^2)||
    # Toy mapping F(R) = R + w * (R . R)
    def F(R_in):
        return [R_in[0] + w[0] * (R_in[0]*R_in[0] + R_in[1]*R_in[1]),
                R_in[1] + w[1] * (R_in[0]*R_in[0] + R_in[1]*R_in[1])]
    
    R_plus = F([r[0] + delta*w[0], r[1] + delta*w[1]])
    R_minus = F([r[0] - delta*w[0], r[1] - delta*w[1]])
    R_center = F(r)
    
    diff0 = R_plus[0] + R_minus[0] - 2*R_center[0]
    diff1 = R_plus[1] + R_minus[1] - 2*R_center[1]
    
    norm_sq = diff0**2 + diff1**2
    return math.sqrt(norm_sq) / (2 * delta**2)

# Simulation loop: initial state (high R_NL) -> body discovery (low R_NL) -> adaptation
t = 0
current_r = list(r_t)
body_discovered = False

# Phase 1: Instability (I_BodyStability holds)
while t < 10 and not body_discovered:
    # Simulate transition that keeps R_NL high initially
    current_r[0] += 0.01
    current_r[1] += 0.01
    t += 1

# Check stability before discovery
nl_before = r_nl(current_r, w, delta)
if nl_before >= threshold:
    body_discovered = True # Assume discovery happens when R_NL drops below threshold

# Phase 2: Discovery (H_BodyInitial holds)
while not body_discovered and t < 20:
    current_r[0] *= 0.99 # Simulate convergence/stabilization
    current_r[1] *= 0.99
    t += 1

# Check final stability
nl_after = r_nl(current_r, w, delta)

# Phase 3: Adaptation (F' applied after discovery)
adaptation_successful = body_discovered and nl_after < threshold

# Final check for the claim structure
if adaptation_successful:
    result_msg = "Body stability must precede capability adaptation"
else:
    result_msg = "Claim failed: Stability not met before adaptation"

print(f"RESULT: {result_msg}, Final R_NL: {nl_after:.2e}")