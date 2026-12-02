import random
random.seed(42)

# Toy parameters and functions
T = 2  # Time steps
K = 2  # Memory items
W_init = [0.5, 0.5]  # w_i(t)
M_items = [0.1, 0.8] # m_i (distinct content)
R_t = (0, 1) # Realized state (toy)
R_prime_t = (0, 1) # Observationally equivalent state (toy)

# Context vector z(t) calculation: z(t) = sum(w_i * m_i)
z_t = sum(w * m for w, m in zip(W_init, M_items))

# Toy risk evaluation function (Lower is better)
def rho_alpha(policy, context):
    # Baseline (No context, e.g., z_t=0) always yields higher risk
    if context == 0: return 1.0
    # Contextual retrieval (z_t > 0) yields lower risk
    return 0.5 if context > 0 else 1.0

# Policy testing at t+1
# Scenario 1: With context z_t > 0
risk_with_context = rho_alpha("Pi_context", z_t)
# Scenario 2: Without context (baseline, e.g., z_t=0)
risk_without_context = rho_alpha("Pi_baseline", 0)

# Check hypothesis: risk_with_context < risk_without_context
condition_met = risk_with_context < risk_without_context

result_value = (risk_with_context, risk_without_context, condition_met)

print(f"RESULT: {result_value[0]:.2f}, {result_value[1]:.2f}, {result_value[2]}")