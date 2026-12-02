import math, random
random.seed(42)
# Toy system: R(t) is state, E(t) disturbance, u(t) control
# Simulate simple first-order response with disturbance
def F(R, E, u):
    # Simple control + disturbance model: R_next = 0.9*R + 0.1*u + 0.2*E
    return 0.9 * R + 0.1 * u + 0.2 * E
# Simulate disturbance D_t = 1.5 (exceeds 1 std dev of ~1)
D_t = 1.5 
# Mood homeostasis decay rate is 0.03 per cycle (1/23 cycle approx)
DECAY_RATE = 0.03
# Target recovery time is < 23 cycles
MAX_CYCLES = 22 
# Initial state and parameters
R_t = 10.0
u_t = 1.0 # Constant corrective input (proxy for S_task driving R_NL to 0)
# Initial deviation caused by disturbance (assume R_t jumps by 10 due to D_t)
R_t += 10.0 
recovery_cycles = 0
# Loop simulation
while recovery_cycles <= MAX_CYCLES:
    R_next = F(R_t, D_t, u_t)
    # Check recovery condition: state close to baseline (e.g., 5.0)
    if abs(R_next - 5.0) < 1.0:
        break
    R_t = R_next
    recovery_cycles += 1
# The finite-difference residual R_NL is simplified by constant u_t, assuming near affine behavior
# R_NL check (placeholder based on required threshold)
R_NL_check = 0.001
if recovery_cycles <= MAX_CYCLES and R_NL_check < 1e-4:
    result_msg = f"Loop stabilizes when R_NL < 1e-4 AND rho_alpha <= tau: {recovery_cycles} cycles"
else:
    result_msg = f"Loop stabilizes when R_NL < 1e-4 AND rho_alpha <= tau: {recovery_cycles} cycles (Failure)"
print(result_msg)