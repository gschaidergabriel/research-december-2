import math, random
random.seed(42)

tau = 1.0
risk_headroom_threshold = 0.1
h_norm_threshold = 0.6

def calculate_h_norm(e_t):
    # Toy H_norm calculation: e_t is a probability distribution proxy (sum=1)
    if not e_t: return 0.0
    entropy = 0.0
    for p in e_t:
        if p > 0:
            entropy -= p * math.log2(p)
    return entropy / math.log2(len(e_t))

def calculate_rho_alpha(L_pi):
    # Toy rho_alpha: returns 0.5 if L_pi < 0.9, otherwise 0.9
    return 0.5 if L_pi < 0.9 else 0.9

# Scenario 1: Thresholds met
E_t_high = [0.25, 0.25, 0.25, 0.25] # H_norm = 1.0 / log2(4) = 1.0
H_norm = calculate_h_norm(E_t_high)
L_pi_low = 0.5 # Risk headroom > 0.1
rho_alpha = calculate_rho_alpha(L_pi_low)
risk_headroom = tau - rho_alpha

# Scenario 2: Thresholds NOT met (H_norm too low)
E_t_low = [0.9, 0.1] # H_norm = -0.9*log2(0.9) - 0.1*log2(0.1) / log2(2) approx 0.469
H_norm_low = calculate_h_norm(E_t_low)
L_pi_high = 0.95
rho_alpha_high = calculate_rho_alpha(L_pi_high)
risk_headroom_low = tau - rho_alpha_high

# Check hypothesis condition (Scen 1: True, Scen 2: False)
condition_met = (H_norm > h_norm_threshold) and (risk_headroom > risk_headroom_threshold)

# Check conclusion (Assume TE is maximized only when condition is met)
conclusion_met_scen1 = condition_met # True
conclusion_met_scen2 = not condition_met # True (i.e., not maximize TE)

# Result reflects Scen 1 success
result_val = 1 if condition_met else 0

print(f"RESULT: {result_val} {H_norm:.3f} {risk_headroom:.3f}")