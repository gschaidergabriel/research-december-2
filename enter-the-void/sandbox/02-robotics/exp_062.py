// Test structural equivalence preservation under generative mapping F
import math, random
random.seed(42)

def F(R, E):
    """Generative mapping: nonlinear mix of state R and potential E"""
    # Simple deterministic nonlinear function
    out = [0.0]*8
    for i in range(8):
        s = 0.0
        for j in range(8):
            s += R[j] * math.sin(1.3*(i+j+1)) * 0.1
            s += E[j] * math.cos(0.7*(i+j+1)) * 0.1
        out[i] = math.tanh(s + 0.5*R[i]*E[i])
    return out

def norm_diff(a, b):
    return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))

def make_equivalent_pair():
    """Generate R_t, R'_t that are structurally equivalent (R ≅ R')"""
    # Observable dims 0-3 identical; hidden dims 4-7 related by fixed isomorphism (sign flip on dim 6, swap 4<->5)
    R = [random.uniform(-1,1) for _ in range(8)]
    Rp = R[:]  # copy
    # Apply isomorphism on hidden subspace
    Rp[4], Rp[5] = R[5], R[4]  # swap
    Rp[6] = -R[6]              # sign flip
    Rp[7] = R[7]               # identity
    return R, Rp

def check_closure(trials=1000):
    max_diff = 0.0
    for _ in range(trials):
        R, Rp = make_equivalent_pair()
        E = [random.uniform(-1,1) for _ in range(8)]
        Rn = F(R, E)
        Rpn = F(Rp, E)
        d = norm_diff(Rn, Rpn)
        max_diff = max(max_diff, d)
        if d >= 1e-6:
            return False, max_diff, d
    return True, max_diff, 0.0

ok, maxd, viol = check_closure(500)
print(f"RESULT: structural_equiv_preserved={ok} max_diff={maxd:.2e} violation={viol:.2e} trials=500")