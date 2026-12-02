import math, random
random.seed(42)

def shannon_entropy(seq):
    if not seq: return 0.0
    counts = {}
    for x in seq: counts[x] = counts.get(x, 0) + 1
    n = len(seq)
    return -sum((c/n) * math.log2(c/n) for c in counts.values())

def transfer_entropy(X_past, Y_past, Y_future, bins=4):
    if len(X_past) < 3: return 0.0
    def bin_val(v): return min(bins-1, max(0, int((v + 2) * bins / 4)))
    triples = [(bin_val(X_past[i]), bin_val(Y_past[i]), bin_val(Y_future[i])) for i in range(len(X_past)-1)]
    joint = {}
    y_fut = {}
    y_past = {}
    y_joint = {}
    for x, yp, yf in triples:
        joint[(x, yp, yf)] = joint.get((x, yp, yf), 0) + 1
        y_fut[yf] = y_fut.get(yf, 0) + 1
        y_past[yp] = y_past.get(yp, 0) + 1
        y_joint[(yp, yf)] = y_joint.get((yp, yf), 0) + 1
    n = len(triples)
    te = 0.0
    for (x, yp, yf), c in joint.items():
        p = c / n
        p_yf = y_fut[yf] / n
        p_yp = y_past[yp] / n
        p_yj = y_joint[(yp, yf)] / n
        if p_yj > 0 and p_yf > 0:
            te += p * math.log2((p * p_yp) / (p_yj * p_yf))
    return max(0.0, te)

def simulate():
    X, Y = [0.0], [0.0]
    for _ in range(200):
        X.append(0.7*X[-1] + 0.3*Y[-1] + random.uniform(-0.5, 0.5))
        Y.append(0.6*Y[-1] + 0.2*X[-1] + random.uniform(-0.5, 0.5))
    return X, Y

X, Y = simulate()
te = transfer_entropy(X[:-1], Y[:-1], Y[1:])
h_norm = shannon_entropy([round(v,1) for v in Y]) / math.log2(4)
bound = 0.1 * h_norm
ok = te < bound
print(f"RESULT: TE={te:.4f} H_norm={h_norm:.4f} bound={bound:.4f} ok={ok}")