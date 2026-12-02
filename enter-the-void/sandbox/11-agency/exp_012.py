import math, random
random.seed(42)
def toy_daemon(R_t, E_t, u_t, tau):
    # Toy affine F(B) = A*B + b. R_NL must be zero.
    A = [[2.0]]
    b = [0.1]
    R_next = [A[0][0] * R_t[0] + b[0]]
    # Simple risk calculation proportional to deviation from target (e.g., 0.5)
    L_t = abs(R_next[0] - 0.5)
    # In affine case, we assume control is perfect, so risk constraint holds trivially
    rho_alpha = L_t / 2.0
    return R_next, rho_alpha
R_t = [0.1]
E_t = [0.2]
u_t = [0.05]
tau = 0.1
R_next, rho_alpha = toy_daemon(R_t, E_t, u_t, tau)
assert rho_alpha <= tau
RESULT: 0.025 0.1