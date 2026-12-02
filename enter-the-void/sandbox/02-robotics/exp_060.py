import random
random.seed(42)
def calculate_rho_alpha(risk_level):
    # Simple proxy for rho_alpha: risk_level itself
    return risk_level * 0.5

def check_body_motion_constraint(R_t, E_t, pi, tau, MaxTime):
    risk = calculate_rho_alpha(pi['risk'])
    rho_alpha_val = risk
    
    is_bounded = rho_alpha_val <= tau
    
    # TimeCost is inversely related to (1 - rho_alpha) for simulation
    time_cost = MaxTime * (1 - rho_alpha_val) * random.random() * 1.1
    
    is_time_constrained = time_cost <= MaxTime * (1 - rho_alpha_val)
    
    return is_bounded and is_time_constrained

# Simulation setup
R_t = "State_A"
E_t = "Env_Data"
tau = 0.3
MaxTime = 100.0
pi = {'risk': 0.2} # Test case where risk <= tau
result = check_body_motion_constraint(R_t, E_t, pi, tau, MaxTime)
result_val = result
RESULT: Body movement cost must scale inversely with risk mitigation. 1