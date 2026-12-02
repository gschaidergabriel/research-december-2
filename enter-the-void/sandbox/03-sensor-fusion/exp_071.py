import math, random
random.seed(42)

def shannon_entropy(dist):
    return -sum(p * math.log2(p) for p in dist if p > 0)

def h_norm(dist):
    K = len(dist)
    return shannon_entropy(dist) / math.log2(K) if K > 1 else 0.0

def obs_equiv(R1, R2, eps=1e-6):
    return all(abs(a - b) < eps for a, b in zip(R1, R2))

def simulate(K=8, trials=1000):
    bound_ok = 0
    total = 0
    for _ in range(trials):
        R_t = [random.random() for _ in range(K)]
        s = sum(R_t)
        R_t = [x/s for x in R_t]
        hn = h_norm(R_t)
        if hn < 0.5:
            R_prime = [x + random.uniform(-0.01, 0.01) for x in R_t]
            s2 = sum(R_prime)
            R_prime = [x/s2 for x in R_prime]
            if obs_equiv(R_t, R_prime):
                bound_ok += 1
            total += 1
    return bound_ok, total, bound_ok/total if total else 0.0

ok, tot, rate = simulate()
print(f"RESULT: H_norm<0.5 cases={ok}/{tot} equivalence_rate={rate:.4f}")