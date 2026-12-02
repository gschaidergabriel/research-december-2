import random
import math
random.seed(42)
def run_cycle(R_t, disturbance, u_t, pole):
    # Simple discrete linear system: R_t+1 = pole*R_t + u_t + disturbance
    R_next = pole * R_t + u_t + disturbance
    return R_next

R_nominal = 10.0
pole = 0.97 # From mood homeostasis
u_max = 0.1
d_max = 0.05
eta = 0.01 # Small learning rate for stability
delta = 0.01 # For finite difference / SPSA proxy
def finite_time_growth(R_t, R_t3):
    # Toy lambda_FT approximation based on state magnitude change
    delta_R_t = abs(R_t)
    delta_R_t3 = abs(R_t3)
    if delta_R_t == 0: return 0.0
    return (1.0/3.0) * math.log(delta_R_t3 / delta_R_t)

# Simulate 3 steps with disturbance applied at t=1
R0 = R_nominal
d1 = d_max * 0.5 # Small disturbance
d2 = d_max * 0.5
d3 = d_max * 0.5
u_t = 0.0 # Nominal control input
R1 = run_cycle(R0, d1, u_t, pole)
R2 = run_cycle(R1, d2, u_t, pole)
R3 = run_cycle(R2, d3, u_t, pole)

# Check hypothesis condition: ||R_{t+3} - R_{t+3}^nominal|| < 0.1 * ||R_t||
error_check = abs(R3 - R_nominal) < 0.1 * abs(R0)
# Check oscillation condition: λ_FT < ln(1.2)
lambda_ft = finite_time_growth(R0, R3)
oscillation_check = lambda_ft < math.log(1.2)

result_str = f"RESULT: ErrorCheck={error_check}, LambdaFT={lambda_ft:.4f}, OscillationCheck={oscillation_check}"
print(result_str)