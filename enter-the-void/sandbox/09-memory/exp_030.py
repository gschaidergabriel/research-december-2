// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters
N_STEPS = 10
THETA_RNL = 0.1
THETA_NOV = 0.5
EPSILON = 0.05
CONTEXT_THRESHOLD = 0.75

# Toy state and weights
R = [0.1] * N_STEPS
W = [random.random() for _ in range(N_STEPS)]
VGP_base = [0.0] * N_STEPS
VGP_no_retrieve = [0.0] * N_STEPS

# Toy functions (simplified)
def R_NL_toy(r, e, delta): return abs(r - 0.5)  # Simplified non-linearity residual check
def goal_switch_toy(t): return t == 3
def novelty_toy(t): return 0.1 if t == 7 else 0.0
def episode_boundary(t): return R_NL_toy(R[t], 0, 0) > THETA_RNL or goal_switch_toy(t) or novelty_toy(t) > THETA_NOV
def cosine_sim(w1, w2): return 1.0 if abs(w1 - w2) < 0.01 else 0.1 # High sim if very close
def retrieve(t1, t2): return True # Assume retrieval succeeds in toy model
def context_match(w1, w2): return cosine_sim(w1, w2) > CONTEXT_THRESHOLD
def calculate_vgp(t, retrieve_bool):
    base = 0.01 * t
    return base + 0.02 if retrieve_bool else base

# Simulation loop
for t in range(N_STEPS):
    is_boundary = episode_boundary(t)
    if is_boundary and t > 0:
        t1 = t - 1
        t2 = t
        if context_match(W[t1], W[t2]) and retrieve(t1, t2):
            VGP_base[t2] = calculate_vgp(t2, True)
            VGP_no_retrieve[t2] = calculate_vgp(t2, False)
        else:
            VGP_base[t2] = calculate_vgp(t2, False)
            VGP_no_retrieve[t2] = calculate_vgp(t2, False)

# Check hypothesis for the first valid boundary event (t=3, based on toy setup)
t_check = 3
if episode_boundary(t_check):
    vgp_test = VGP_base[t_check]
    vgp_no_retrieve_test = VGP_no_retrieve[t_check]
    improvement = vgp_test - vgp_no_retrieve_test
    print(f"RESULT: {t_check} {vgp_test} {vgp_no_retrieve_test} {improvement}")
else:
    print("RESULT: No episode boundary found in toy sequence")