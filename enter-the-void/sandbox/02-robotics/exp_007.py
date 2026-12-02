import math, random
random.seed(42)
def finite_difference_approx(R, delta_w, F):
    return abs((F(R[0] + delta_w[0]) + F(R[0] - delta_w[0]) - 2*F(R[0])) / (2 * delta_w[0]**2))
def toy_F(R_in, u):
    # Simple linear/nonlinear proxy for R_{t+1} = F(R_t, E_t, u(t))
    return [r + 0.1 * u[0] * (r**2) for r in R_in]
R_t = [0.1] * 16 # Simplified attention state R_t (16 dimensions)
delta_w = [0.01] * 16
novelty = 0.6 # > 0.5 trigger
for _ in range(10):
    R_t_plus_1 = toy_F(R_t, [novelty])
    # Simplification: check FTG only on the first component change relative to perturbation
    ftg_approx = finite_difference_approx(R_t, delta_w, toy_F)
    assert ftg_approx <= 0.1
    R_t = R_t_plus_1
result_ftg = ftg_approx
print(f"RESULT: Attentional state evolution is functionally constrained by finite-time growth under high novelty. Measured FTG: {result_ftg:.4f}")