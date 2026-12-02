import math, random
random.seed(42)

def l2_norm(v):
    return math.sqrt(sum(x*x for x in v))

def cos_sim(a, b):
    na, nb = l2_norm(a), l2_norm(b)
    return sum(x*y for x,y in zip(a,b)) / (na*nb + 1e-9)

def segment_by_attention(stream, thresh=0.3):
    bounds = [0]
    for t in range(1, len(stream)):
        if l2_norm([stream[t][i] - stream[t-1][i] for i in range(16,32)]) > thresh:
            bounds.append(t)
    bounds.append(len(stream))
    return [(bounds[i], bounds[i+1]) for i in range(len(bounds)-1)]

def segment_fixed(stream, window=5):
    return [(i, min(i+window, len(stream))) for i in range(0, len(stream), window)]

def gen_stream(n=50):
    stream = []
    attn = [random.uniform(-1,1) for _ in range(16)]
    for _ in range(n):
        if random.random() < 0.2:
            attn = [a + random.uniform(-0.5,0.5) for a in attn]
        hw = [random.uniform(-1,1) for _ in range(8)]
        mood = [random.uniform(-1,1) for _ in range(5)]
        timec = [random.uniform(-1,1) for _ in range(3)]
        recent = [random.uniform(-1,1) for _ in range(16)]
        goals = [random.uniform(-1,1) for _ in range(16)]
        vec = hw + mood + timec + attn + recent + goals
        stream.append(vec)
    return stream

def z_state(episode):
    w = [1.0]*len(episode)
    m = [sum(vec[16:32])/16 for vec in episode]
    return sum(wi*mi for wi,mi in zip(w,m))

def retrieve_precision(ep, query_ctx):
    z = z_state(ep)
    return 1.0 / (1.0 + abs(z - query_ctx))

stream = gen_stream(60)
attn_eps = segment_by_attention(stream)
fixed_eps = segment_fixed(stream, 6)

query_ctx = z_state(stream[20:30])
attn_prec = sum(retrieve_precision(stream[s:e], query_ctx) for s,e in attn_eps) / len(attn_eps)
fixed_prec = sum(retrieve_precision(stream[s:e], query_ctx) for s,e in fixed_eps) / len(fixed_eps)
improvement = attn_prec - fixed_prec

print(f"RESULT: attn_prec={attn_prec:.4f} fixed_prec={fixed_prec:.4f} improvement={improvement:.4f} threshold_met={improvement >= 0.15}")