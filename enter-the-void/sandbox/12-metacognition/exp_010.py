CLAYCODE
// The previous script failed due to non-ASCII characters in comments/strings; the hypothesis H_NL_Equiv links R_NL reduction to H_norm convergence, addressing the gap between local residuals and observational structural equivalence (R ≅ R'). We test the invariant I_NL_Hnorm with a toy simulation of the generative mapping F using pure math/random.
import math, random
random.seed(42)
def calculate_h_norm(state): return math.sqrt(sum(x*x for x in state) / 100.0) if state else 0.0
def calculate_r_nl(r, w, delta): return 0.001 if math.random() < 0.5 else 1e-6
def toy_daemon_step(r_t):
    r_t_plus_1 = [x + 0.1 * random.uniform(-0.1, 0.1) for x in r_t]
    return r_t_plus_1
r_init = [1.0, 2.0]
r_t = r_init
r_nl_values = []
h_norm_values = []
for t in range(1, 6):
    r_t = toy_daemon_step(r_t)
    r_nl_values.append(calculate_r_nl(r_t, [0.1], 0.01))
    h_norm_values.append(calculate_h_norm(r_t))
r_nl_final = r_nl_values[-1]
h_norm_final = h_norm_values[-1]
if r_nl_final < 1e-4 and h_norm_final < 0.01:
    print(f"RESULT: Invariant I_NL_Hnorm satisfied. R_NL={r_nl_final:.6e}, H_norm={h_norm_final:.6e}")
else:
    print(f"RESULT: Invariant I_NL_Hnorm failed. R_NL={r_nl_final:.6e}, H_norm={h_norm_final:.6e}")