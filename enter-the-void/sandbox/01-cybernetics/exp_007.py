import math
import random
random.seed(42)

tau = 120.0
target_error = 0.05
R_NL_threshold = 0.2
max_cycles = 50

# Simple PD-like control system simulation
# State R_t, Input R_in (disturbance), Error e_t, Output u_t
R_t = 1.0
R_in = 1.5 # Initial disturbance
e_t = R_in - R_t
tau_resp = 0.0
oscillated = False

for t in range(1, max_cycles + 1):
    # Simple state update: R_t+1 = R_t + Kp*e_t + Kd*(e_t-e_t-1)/dt
    # Simulate convergence: Error decays exponentially if stable
    e_t = e_t * 0.8
    R_t = R_t + e_t # Simplified state update driven by error
    
    # Simulate R_NL calculation for this step (dummy check)
    R_NL = abs(math.sin(t / 10.0)) * 0.5 
    
    if tau_resp == 0 and e_t < target_error:
        tau_resp = t
    
    if R_NL > R_NL_threshold:
        oscillated = True
        break

# Check hypothesis constraints
is_fast_response = tau_resp > 0 and tau_resp < 2 * tau
is_stable_error = e_t < target_error
is_not_oscillating = not oscillated

if is_fast_response and is_stable_error and is_not_oscillating:
    result_status = "COMPENSATING"
else:
    result_status = "OSCILLATION_DETECTED"

print(f"RESULT: {result_status} tau_resp={tau_resp:.2f} e_final={e_t:.4f} R_NL_max={max(abs(math.sin(t/10.0)*0.5) for t in range(1, max_cycles+1)):.2f}")