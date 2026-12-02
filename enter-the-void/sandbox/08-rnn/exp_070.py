import math
import random

random.seed(42)

def shannon_entropy(dist):
    return -sum(p * math.log2(p) for p in dist if p > 0)

def normalized_entropy(dist, k):
    h = shannon_entropy(dist)
    return h / math.log2(k) if k > 1 else 0.0

def transfer_entropy(source, target, lag=1):
    n = len(source) - lag
    if n <= 0: return 0.0
    joint = {}
    marg_t = {}
    marg_tp = {}
    marg_s = {}
    for i in range(n):
        s = source[i]
        t = target[i]
        tp = target[i + lag]
        joint[(s, t, tp)] = joint.get((s, t, tp), 0) + 1
        marg_t[t] = marg_t.get(t, 0) + 1
        marg_tp[tp] = marg_tp.get(tp, 0) + 1
        marg_s[s] = marg_s.get(s, 0) + 1
    total = n
    te = 0.0
    for (s, t, tp), cnt in joint.items():
        p = cnt / total
        p_s_t = joint.get((s, t), 0) / total
        p_tp_t = joint.get((t, tp), 0) / total
        p_t = marg_t[t] / total
        if p_s_t > 0 and p_tp_t > 0 and p_t > 0:
            te += p * math.log2(p * p_t / (p_s_t * p_tp_t))
    return max(0.0, te)

def simulate():
    early = [random.random() for _ in range(200)]
    feedback = [0.0] * 200
    attention_repr = [0.5] * 200
    
    H_THRESH = 0.35
    TE_THRESH = 0.15
    TAU_MAX = 0.5
    risk = 0.0
    resolved = False
    resolution_step = -1
    
    for t in range(1, 200):
        pred = sum(feedback[max(0, t-5):t]) / 5.0
        attention_repr[t] = 0.7 * attention_repr[t-1] + 0.3 * (early[t] - pred)
        
        dist = [abs(attention_repr[t]), 1.0 - abs(attention_repr[t])]
        h_norm = normalized_entropy(dist, 2)
        
        te = transfer_entropy(feedback[:t], early[:t])
        
        risk = 0.8 * risk + 0.2 * h_norm
        
        if t > 10:
            feedback[t] = 0.6 * feedback[t-1] + 0.4 * (attention_repr[t] - early[t])
        
        if not resolved and h_norm < H_THRESH and te > TE_THRESH and risk <= TAU_MAX:
            resolved = True
            resolution_step = t
    
    final_h = normalized_entropy([abs(attention_repr[-1]), 1-abs(attention_repr[-1])], 2)
    final_te = transfer_entropy(feedback, early)
    final_risk = risk
    return resolved, resolution_step, final_h, final_te, final_risk, TAU_MAX

resolved, step, h, te, risk, tau_max = simulate()
print(f"RESULT: resolved={resolved} step={step} h_norm={h:.4f} TE={te:.4f} risk={risk:.4f} tau_max={tau_max}")