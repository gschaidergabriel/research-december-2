import math, random
random.seed(42)

d = 4
def mat_vec(A, x): return [sum(A[i][j]*x[j] for j in range(d)) for i in range(d)]
def vec_add(a, b): return [a[i]+b[i] for i in range(d)]
def vec_sub(a, b): return [a[i]-b[i] for i in range(d)]
def vec_scale(s, x): return [s*x[i] for i in range(d)]
def vec_norm(x): return math.sqrt(sum(v*v for v in x))
def outer(x, y): return [[x[i]*y[j] for j in range(d)] for i in range(d)]
def mat_add(A, B): return [[A[i][j]+B[i][j] for j in range(d)] for i in range(d)]
def mat_sub(A, B): return [[A[i][j]-B[i][j] for j in range(d)] for i in range(d)]
def mat_norm_fro(A): return math.sqrt(sum(A[i][j]**2 for i in range(d) for j in range(d)))

def make_F(Q_scale=0.3):
    A = [[0.8 if i==j else 0.05 for j in range(d)] for i in range(d)]
    B = [[0.1 if i==j else 0.0 for j in range(d)] for i in range(d)]
    C = [[0.2 if i==j else 0.0 for j in range(d)] for i in range(d)]
    def F(R, E, u):
        lin = vec_add(vec_add(mat_vec(A, R), mat_vec(B, E)), mat_vec(C, u))
        quad = [Q_scale * sum(R[k]*R[k] for k in range(d)) * (0.1 if i==0 else 0.0) for i in range(d)]
        return vec_add(lin, quad)
    return F, A, B, C

def R_NL(F, R, u, delta=0.01):
    Rp = vec_add(R, vec_scale(delta, u))
    Rm = vec_sub(R, vec_scale(delta, u))
    Fp = F(Rp, [0]*d, [0]*d)
    Fm = F(Rm, [0]*d, [0]*d)
    F0 = F(R, [0]*d, [0]*d)
    num = vec_sub(vec_add(Fp, Fm), vec_scale(2, F0))
    den = 2 * delta * delta
    return vec_norm(vec_scale(1/den, num))

F_nom, A_nom, B_nom, C_nom = make_F(0.3)
F_new, A_new, B_new, C_new = make_F(0.6)

R = [random.uniform(-1,1) for _ in range(d)]
E = [0]*d
u = [random.uniform(-0.5,0.5) for _ in range(d)]

baseline_RNL = []
for _ in range(100):
    R = F_nom(R, E, u)
    baseline_RNL.append(R_NL(F_nom, R, u))
thresh = 0.15
assert max(baseline_RNL) < thresh, f"baseline spike {max(baseline_RNL)}"

morph_cycle = 200
detected = False
detect_cycle = 0
reconverge_cycle = 0
F_est_A = [row[:] for row in A_nom]

for t in range(500):
    if t == morph_cycle:
        F_true = F_new
        A_true = A_new
    else:
        F_true = F_nom
        A_true = A_nom
    R = F_true(R, E, u)
    rnl = R_NL(F_true, R, u)
    if not detected and rnl > thresh:
        detected = True
        detect_cycle = t - morph_cycle
    if detected and t > morph_cycle:
        for i in range(d):
            for j in range(d):
                F_est_A[i][j] = 0.95*F_est_A[i][j] + 0.05*(R[i] - mat_vec(B_true, E)[i] - mat_vec(C_true, u)[i]) * (R[j] if vec_norm(R)>1e-6 else 1.0)
        if mat_norm_fro(mat_sub(F_est_A, A_true)) < 0.1:
            reconverge_cycle = t - morph_cycle
            break

print(f"RESULT: detect_cycles={detect_cycle} reconverge_cycles={reconverge_cycle} RNL_peak={max(baseline_RNL):.3f}")