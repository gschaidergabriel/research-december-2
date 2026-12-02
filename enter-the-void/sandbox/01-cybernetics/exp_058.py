// Fixed: use stable linear mapping (eigenvalues < 1), correct oscillation formula with tau, bounded state evolution
import math, random
random.seed(42)

def mat_vec_mul(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]

def vec_add(a, b):
    return [a[i] + b[i] for i in range(len(a))]

def vec_sub(a, b):
    return [a[i] - b[i] for i in range(len(a))]

def vec_scale(s, v):
    return [s * v[i] for i in range(len(v))]

def vec_norm(v):
    return math.sqrt(sum(x*x for x in v))

def R_NL(F, B, w, delta):
    Bp = vec_add(B, vec_scale(delta, w))
    Bm = vec_sub(B, vec_scale(delta, w))
    F_Bp = F(Bp)
    F_Bm = F(Bm)
    F_B = F(B)
    num = vec_sub(vec_add(F_Bp, F_Bm), vec_scale(2, F_B))
    return vec_scale(1.0 / (2 * delta * delta), num)

# Stable linear mapping: eigenvalues = 0.9, 0.8 (both < 1)
A = [[0.9, 0.1], [-0.1, 0.8]]
def F_lin(x):
    return mat_vec_mul(A, x)

# Nonlinear mapping with quadratic term
Q = [[[0.01, 0], [0, 0]], [[0, 0], [0, 0.01]]]
def F_nl(x):
    lin = mat_vec_mul(A, x)
    quad = [sum(Q[i][j][k] * x[j] * x[k] for j in range(2) for k in range(2)) for i in range(2)]
    return vec_add(lin, quad)

tau = 1.0
delta = 1e-4
w = [1.0, 0.0]
R = [0.5, -0.3]

max_rnl_lin = 0.0
max_osc_lin = 0.0
max_rnl_nl = 0.0
max_osc_nl = 0.0

for t in range(100):
    # Linear system
    R_next = F_lin(R)
    rnl_vec = R_NL(F_lin, R, w, delta)
    rnl = vec_norm(rnl_vec)
    osc = vec_norm(vec_sub(R_next, R)) / tau
    max_rnl_lin = max(max_rnl_lin, rnl)
    max_osc_lin = max(max_osc_lin, osc)
    R = R_next
    
    # Nonlinear system (reset initial state)
    if t == 0:
        R = [0.5, -0.3]
    R_next = F_nl(R)
    rnl_vec = R_NL(F_nl, R, w, delta)
    rnl = vec_norm(rnl_vec)
    osc = vec_norm(vec_sub(R_next, R)) / tau
    max_rnl_nl = max(max_rnl_nl, rnl)
    max_osc_nl = max(max_osc_nl, osc)
    R = R_next

stable_lin = max_rnl_lin < 1e-6 and max_osc_lin < 1e-3
stable_nl = max_rnl_nl < 1e-6 and max_osc_nl < 1e-3

print(f"Linear: max_R_NL={max_rnl_lin:.2e}, max_osc={max_osc_lin:.2e}, stable={stable_lin}")
print(f"Nonlinear: max_R_NL={max_rnl_nl:.2e}, max_osc={max_osc_nl:.2e}, stable={stable_nl}")
assert stable_lin, f"Linear failed: max_R_NL={max_rnl_lin:.2e}, max_osc={max_osc_lin:.2e}"
assert not stable_nl, f"Nonlinear should be unstable: max_R_NL={max_rnl_nl:.2e}"
print(f"RESULT: Linear loop stable (R_NL={max_rnl_lin:.2e}, osc={max_osc_lin:.2e}), Nonlinear unstable (R_NL={max_rnl_nl:.2e})")