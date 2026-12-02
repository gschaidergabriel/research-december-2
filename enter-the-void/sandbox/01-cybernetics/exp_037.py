import math, random
random.seed(42)
def toy_system(R_t, u_t, theta):
    # Simple linear/nonlinear system for testing control/oscillation
    # R_{t+1} = F(R_t, E_t, u_t). Here E_t is absorbed into R_t dynamics for simplicity
    R_next = 0.9 * R_t + 0.1 * u_t + theta * R_t * u_t # Non-linearity term
    return R_next

def run_simulation(R_init, u_disturb, theta_nl):
    R_history = [R_init]
    risk_history = [0.0] # Assuming initial risk is minimal
    R_NL_history = [0.0]
    tau_comp = 999
    osc_on = False
    for t in range(1, 100):
        u_t = u_disturb if t < 30 else 0.0 # Disturbance for 30 cycles
        R_t = R_history[-1]
        R_next = toy_system(R_t, u_t, theta_nl)
        R_history.append(R_next)
        
        # Mock Risk and R_NL calculation
        risk = 0.01 + 0.1 * abs(R_next - 0.5) # Risk deviation from target 0.01
        R_NL = 0.1 * abs(R_next - (0.9 * R_t + theta_nl * R_t * u_t)) # Residual based on actual vs simplified model
        risk_history.append(risk)
        R_NL_history.append(R_NL)

        if risk <= 0.01 + 0.01 and tau_comp > 50:
            tau_comp = t
        if R_NL > 0.1 * (1.0 - 0.1): # Mock H_norm as fixed high value for threshold check
            osc_on = True
    return tau_comp, osc_on, risk_history[-1]

R_init = 0.5
u_disturb = 1.0
theta_nl = 0.2 # Set to trigger R_NL > 0.1 threshold eventually
tau_comp, osc_on, final_R = run_simulation(R_init, u_disturb, theta_nl)
result_str = f"{tau_comp <= 50} AND {not osc_on}"
print(f"RESULT: {result_str} | tau_comp={tau_comp} | R_NL_osc={osc_on}")