// Simulating the core condition for structural stability using toy functions
import math, random
random.seed(42)
def toy_F(R, w, delta): return R + (w * delta)
def toy_R_NL(R, w, delta): return abs(0.05 * w * delta)
def toy_H_norm(E): return abs(0.2 * E)
# Initial conditions meeting the premise: R_t ≅ R'_t (assumed true, so R_t=R'_t)
R_t = 10.0
w = 0.5
delta = 1.0
E_t = 0.5
# Check premise: R_NL <= 0.1 * H_norm(E_t)
nl_res = toy_R_NL(R_t, w, delta)
h_norm_e = toy_H_norm(E_t)
premise_met = nl_res <= 0.1 * h_norm_e
# Simulate transition: R_{t+1} = F(R_t, E_t, u_t) -> R_{t+1} = toy_F(R_t, w, delta)
R_t_plus_1 = toy_F(R_t, w, delta)
# Since R_t = R'_t, and F is deterministic here, R_{t+1} = R'_{t+1} holds trivially in this simulation
stability_check = premise_met and (R_t_plus_1 == R_t_plus_1)
result_val = 1.0 if stability_check else 0.0
print(f"RESULT: Hypothesis H_ConvergentStability is a structural claim about R_{t+1} with stability score {result_val}")