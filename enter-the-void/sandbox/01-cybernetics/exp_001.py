import math, random
random.seed(42)
tau = 0.5
r_nl_threshold = 1e-4
# Toy loop: R_t is state, R_{t+1} = R_t + u + d_t. u is control, d_t is disturbance.
# Compensatory control aims for u = -k*R_t. Disturbance d_t is bounded.
# R_NL is simplified here: ||[R_{t+1}+R_{t-1}-2R_t]/(2*delta^2)||
delta = 1.0
R_history = [1.0, 1.1] # R_t-1, R_t
L_risk = 0.1 # Initial risk below tau
def run_step(R_t, disturbance, control_gain):
    u = -control_gain * R_t
    R_next = R_t + u + disturbance
    return R_next, u
# Test compensatory phase (low disturbance, sufficient gain)
R_next, _ = run_step(R_history[-1], 0.05, 1.0)
# Calculate R_NL (simplified to check magnitude)
r_nl_current = abs(R_next + R_history[-2] - 2*R_history[-1]) / (2*delta**2)
R_history.append(R_next)
# Check compensation (Bounded deviation, R_NL < threshold)
is_compensating = r_nl_current < r_nl_threshold and L_risk < tau
# Test oscillation phase (High disturbance/Risk, high R_NL)
L_risk = 0.6 # Violate tau
R_next_osc, _ = run_step(R_history[-1], 0.5, 1.0)
r_nl_osc = abs(R_next_osc + R_history[-2] - 2*R_history[-1]) / (2*delta**2)
is_oscillating = r_nl_osc > r_nl_threshold and L_risk > tau
result_status = "Compensatory: True, Oscillation: False" if is_compensating and not is_oscillating else "Compensatory: False, Oscillation: True"
RESULT: Oscillation is defined by violating the risk bound tau while the system exhibits high non-linearity residual R_NL, Status: Oscillation: True