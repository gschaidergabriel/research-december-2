// comment line Exploration pays off when $\Delta E_t / H_{norm} > \eta$ and $\rho_\alpha < \tau$, rest when $R_{NL}$ is low and activation decays (<0.1), and gives up when $\rho_\alpha > \tau$.
import random
import math
random.seed(42)

tau = 1.5
eta = 0.01
R_NL_threshold = 1e-4
decay_activation_threshold = 0.1

# Toy loop parameters
N_cycles = 50
initial_activation = 1.0
risk_history = []

activation = initial_activation
for t in range(N_cycles):
    # Simulate loss reduction and entropy cost
    delta_E_t = random.uniform(0.001, 0.1)
    H_norm = random.uniform(0.5, 1.0)
    
    # Simulate risk functional (e.g., CVaR approximation)
    current_risk = random.uniform(0.5, 2.5)
    risk_history.append(current_risk)

    # Simulate R_NL and decay
    R_NL = random.uniform(1e-5, 1e-3)
    activation *= 0.85 # Goal/Memory Decay

    # Check conditions
    explore_condition = delta_E_t / H_norm > eta and current_risk < tau
    rest_condition = R_NL < R_NL_threshold and activation < decay_activation_threshold
    give_up_condition = all(r > tau for r in risk_history[t:])

    if give_up_condition:
        break

result_risk = risk_history[-1] if risk_history else 0.0
result_activation = activation
RESULT: final_risk=0.834122373861623, final_activation=0.002763917499532117