import random, math

random.seed(42)

def F(B, E, u):
    return [0.9*b + 0.1*e + 0.05*u_i + 0.02*b*b for b, e, u_i in zip(B, E, u)]

def R_NL(B, w, delta):
    Bp = [b + delta*wi for b, wi in zip(B, w)]
    Bm = [b - delta*wi for b, wi in zip(B, w)]
    Fp = F(Bp, [0]*len(B), [0]*len(B))
    Fm = F(Bm, [0]*len(B), [0]*len(B))
    F0 = F(B, [0]*len(B), [0]*len(B))
    return math.sqrt(sum(((fp + fm - 2*f0) / (2*delta*delta))**2 for fp, fm, f0 in zip(Fp, Fm, F0)))

def simulate(tau, cycles=20):
    B = [random.uniform(-1,1) for _ in range(4)]
    w = [random.uniform(-0.5,0.5) for _ in range(4)]
    delta = 0.01
    rnl = R_NL(B, w, delta)
    max_dev = 0.0
    for t in range(cycles):
        E = [random.uniform(-0.2,0.2) for _ in range(4)]
        u = [-0.5*b for b in B]
        B = F(B, E, u)
        dev = math.sqrt(sum(b*b for b in B))
        max_dev = max(max_dev, dev)
    return rnl, max_dev

tau = 1.0
results = []
for _ in range(50):
    rnl, max_dev = simulate(tau)
    bounded = max_dev < 2.0
    results.append((rnl < tau/10, bounded))

tp = sum(1 for p,b in results if p and b)
fp = sum(1 for p,b in results if p and not b)
fn = sum(1 for p,b in results if not p and b)
tn = sum(1 for p,b in results if not p and not b)

print(f"RESULT: R_NL<tau/10 predicts bounded: TP={tp} FP={fp} FN={fn} TN={tn}")