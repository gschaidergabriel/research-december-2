import random, math

random.seed(42)

def affine_F(B, A, b):
    return [sum(A[i][j] * B[j] for j in range(len(B))) + b[i] for i in range(len(b))]

def vec_add(u, v):
    return [u[i] + v[i] for i in range(len(u))]

def vec_sub(u, v):
    return [u[i] - v[i] for i in range(len(u))]

def vec_scale(v, s):
    return [s * x for x in v]

def vec_norm(v):
    return math.sqrt(sum(x*x for x in v))

def R_NL(B, w, delta, A, b):
    Bp = vec_add(B, vec_scale(w, delta))
    Bm = vec_sub(B, vec_scale(w, delta))
    F_Bp = affine_F(Bp, A, b)
    F_Bm = affine_F(Bm, A, b)
    F_B = affine_F(B, A, b)
    num = vec_sub(vec_add(F_Bp, F_Bm), vec_scale(F_B, 2))
    val = vec_scale(num, 1.0 / (2 * delta * delta))
    return vec_norm(val)

n = 5
A = [[random.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
b = [random.uniform(-1, 1) for _ in range(n)]
B = [random.uniform(-1, 1) for _ in range(n)]
w = [random.uniform(-1, 1) for _ in range(n)]

for delta in [1e-1, 1e-2, 1e-3, 1e-4, 1e-5]:
    r = R_NL(B, w, delta, A, b)
    assert r < 1e-12, f"R_NL={r} not zero at delta={delta}"
    print(f"delta={delta:.0e} R_NL={r:.2e}")

print("RESULT: R_NL=0.0 for affine F across all delta (max residual < 1e-12)")