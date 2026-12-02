import math, random
random.seed(42)

def entropy_norm(attn, K=16):
    total = sum(attn) or 1.0
    probs = [a/total for a in attn]
    H = -sum(p*math.log2(p) for p in probs if p>0)
    return H/math.log2(K)

def pid_synergy(attn, mem, goal):
    mi_attn_mem = sum(min(a,m) for a,m in zip(attn,mem))/max(sum(attn),sum(mem),1e-9)
    mi_attn_goal = sum(min(a,g) for a,g in zip(attn,goal))/max(sum(attn),sum(goal),1e-9)
    mi_mem_goal = sum(min(m,g) for m,g in zip(mem,goal))/max(sum(mem),sum(goal),1e-9)
    mi_joint = sum(min(a,m,g) for a,m,g in zip(attn,mem,goal))/max(sum(attn),sum(mem),sum(goal),1e-9)
    return max(0.0, mi_joint - (mi_attn_mem + mi_attn_goal + mi_mem_goal)/3.0)

def consolidation_delta(activation):
    return max(0.0, activation - 0.85*activation)

def check_gate(attn, mem, goal, activation):
    Hn = entropy_norm(attn)
    S = pid_synergy(attn, mem, goal)
    gate = (Hn < 0.35 and S > 0.22)
    cons = consolidation_delta(activation) > 0.15
    return gate == cons, Hn, S, consolidation_delta(activation)

results = []
for _ in range(200):
    attn = [random.random() for _ in range(16)]
    mem = [random.random() for _ in range(16)]
    goal = [random.random() for _ in range(16)]
    activation = random.random()
    ok, Hn, S, cd = check_gate(attn, mem, goal, activation)
    results.append((ok, Hn, S, cd))

passed = sum(1 for r in results if r[0])
avg_Hn = sum(r[1] for r in results)/len(results)
avg_S = sum(r[2] for r in results)/len(results)
avg_cd = sum(r[3] for r in results)/len(results)

print(f"RESULT: pass_rate={passed/len(results):.3f} avg_Hn={avg_Hn:.3f} avg_S={avg_S:.3f} avg_consolidation={avg_cd:.3f}")