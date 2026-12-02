import math, random
random.seed(42)

def F_linear(B):  # affine: R_NL = 0
    return [2.0 * x + 0.5 for x in B]

def F_nonlinear(B):  # quadratic: R_NL > 0
    return [0.5 * x * x + 0.1 * x for x in B]

def R_NL(F, B, w, delta):
    Bp = [b + delta * wi for b, wi in zip(B, w)]
    Bm = [b - delta * wi for b, wi in zip(B, w)]
    Fp, Fm, F0 = F(Bp), F(Bm), F(B)
    num = [(fp + fm - 2.0 * f0) for fp, fm, f0 in zip(Fp, Fm, F0)]
    return math.sqrt(sum(n * n for n in num)) / (2.0 * delta * delta)

def simulate_loop(F, steps=50, dim=4, delta=1e-4):
    R = [random.uniform(-1, 1) for _ in range(dim)]
    w = [random.uniform(-1, 1) for _ in range(dim)]
    rho_alpha, tau = 0.05, 0.1  # bounded risk
    residuals, oscillations = [], []
    for t in range(steps):
        rnl = R_NL(F, R, w, delta)
        residuals.append(rnl)
        R_next = F(R)
        osc = math.sqrt(sum((a - b) ** 2 for a, b in zip(R_next, R))) / tau
        oscillations.append(osc)
        R = R_next
    return residuals, oscillations

# Test linear mapping (should stabilize: R_NL ~ 0)
res_lin, osc_lin = simulate_loop(F_linear)
max_rnl_lin = max(res_lin)
max_osc_lin = max(osc_lin)
stable_lin = max_rnl_lin < 1e-6 and max_osc_lin < 1e-3

# Test nonlinear mapping (should NOT stabilize: R_NL > 1e-6)
res_nlin, osc_nlin = simulate_loop(F_nonlinear)
max_rnl_nlin = max(res_nlin)
max_osc_nlin = max(osc_nlin)
stable_nlin = max_rnl_nlin < 1e-6 and max_osc_nlin < 1e-3

# Verify hypothesis: linear stable, nonlinear unstable
assert stable_lin, f"Linear failed: max_R_NL={max_rnl_lin:.2e}, max_osc={max_osc_lin:.2e}"
assert not stable_nlin, f"Nonlinear incorrectly stable: max_R_NL={max_rnl_nlin:.2e}"

print(f"RESULT: Linear R_NL_max={max_rnl_lin:.2e} osc_max={max_osc_lin:.2e} stable={stable_lin} | Nonlinear R_NL_max={max_rnl_nlin:.2e} osc_max={max_osc_nlin:.2e} stable={stable_nlin}")