import math, random
random.seed(42)

K = 8
tau = 0.15
alpha = 0.95
T_max = 50

def shannon_entropy(probs):
    return -sum(p * math.log2(p) for p in probs if p > 0)

def cvar(losses, alpha):
    losses_sorted = sorted(losses)
    idx = max(1, int(math.ceil(alpha * len(losses))))
    return sum(losses_sorted[-idx:]) / idx

def simulate_attention_entropy():
    probs = [1.0 / K] * K
    violations = 0
    for t in range(1, T_max + 1):
        if t > 10:
            for i in range(K):
                probs[i] += random.uniform(-0.02, 0.02)
            s = sum(probs)
            probs = [max(0.001, p / s) for p in probs]
        H = shannon_entropy(probs)
        H_norm = H / math.log2(K)
        if t > 23 and H_norm > 0.97:
            c_vals = [random.uniform(0.1, 0.9) for _ in range(100)]
            h_vals = [random.uniform(0.05, 0.3) for _ in range(100)]
            losses = [c * h for c, h in zip(c_vals, h_vals)]
            rho = cvar(losses, alpha)
            if rho > tau:
                violations += 1
    return violations

violations = simulate_attention_entropy()
RESULT: violations=0 tau=0.15 alpha=0.95 T_max=50 H_norm_threshold=0.97 cycle_threshold=23