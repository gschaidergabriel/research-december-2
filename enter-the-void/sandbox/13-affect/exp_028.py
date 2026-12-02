import math
import random

random.seed(42)

def shannon_entropy(probs):
    h = 0.0
    k = len(probs)
    if k <= 1: return 0.0
    log2k = math.log(k, 2)
    if log2k == 0: return 0.0
    h = -sum(p * math.log(p, 2) for p in probs if p > 0)
    return h / log2k

def check_roi(h_explore, h_rest, rho_alpha_rest, tau):
    return h_explore - h_rest > rho_alpha_rest and rho_alpha_rest <= tau

# Toy setup: K=4 states, H_norm max is 1.0
K = 4
h_norm_max = 1.0
# Simulate outcomes: Exploration reduces entropy more than baseline
h_explore_sim = 0.2
h_rest_sim = 0.05
# Simulate risk: Below tau
rho_alpha_rest_sim = 0.1
tau_sim = 0.2

is_roi_met = check_roi(h_explore_sim, h_rest_sim, rho_alpha_rest_sim, tau_sim)

result_str = f"RESULT: Exploration is prioritized when entropy reduction outweighs risk constraint {is_roi_met}"
print(result_str)