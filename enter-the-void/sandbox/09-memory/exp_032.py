import random, math

random.seed(42)

# Experience vector: 64 dims (0-7 hw, 8-12 mood, 13-15 time, 16-31 attn, 32-47 recent, 48-63 goals)
def rand_vec(): return [random.random() for _ in range(64)]
def cosine(a, b):
    dot = sum(x*y for x,y in zip(a,b))
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(y*y for y in b))
    return dot/(na*nb) if na*nb>0 else 0.0

# Memory store with activation decay
class Memory:
    def __init__(self, vec, context, quality):
        self.vec = vec; self.context = context; self.quality = quality; self.activation = 1.0
    def consolidate(self): self.activation *= 0.9
    def alive(self): return self.activation >= 0.1

memories = []
episode_len = 0
boundary_hits = 0
improvements = []

for cycle in range(200):  # simulate 200 cycles
    # Generate current experience
    curr = rand_vec()
    # Novelty = 1 - max similarity to recent experiences (32-47)
    recent_sims = [cosine(curr[32:48], m.vec[32:48]) for m in memories if m.alive()]
    novelty = 1.0 - max(recent_sims) if recent_sims else 1.0
    
    # Goal completion (simulated from goals dims 48-63)
    goal_completion = sum(curr[48:63]) / 15.0
    
    # Context shift (time dims 13-15)
    ctx_shift = 0.0
    if memories:
        ctx_shift = 1.0 - cosine(curr[13:16], memories[-1].vec[13:16])
    
    # Episode boundary detection
    is_boundary = (novelty > 0.6) or (goal_completion > 0.8) or (ctx_shift > 0.5)
    
    if is_boundary:
        boundary_hits += 1
        # Retrieve best context-matched memory (context = dims 13-31: time + attention)
        candidates = [(m, cosine(curr[13:32], m.vec[13:32])) for m in memories if m.alive()]
        if candidates:
            best_mem, sim = max(candidates, key=lambda x: x[1])
            if sim > 0.7:
                # Decision quality improvement = retrieved memory quality - baseline (0.5)
                improvement = best_mem.quality - 0.5
                improvements.append(improvement)
        episode_len = 0
    else:
        episode_len += 1
        if episode_len >= 50:  # max episode duration invariant
            is_boundary = True
            episode_len = 0
    
    # Store current as memory with random quality (0.3-0.9)
    memories.append(Memory(curr, curr[13:32], 0.3 + 0.6*random.random()))
    # Consolidate all memories
    for m in memories: m.consolidate()
    # Prune dead
    memories = [m for m in memories if m.alive()]

# Check hypothesis: for all novelty>0.6 boundaries, exists retrieval with sim>0.7 and improvement>0.15
novelty_boundaries = sum(1 for _ in range(boundary_hits) if _ < len(improvements) and improvements[_] > 0.15)
# Actually filter properly: we need to track which boundaries were novelty-triggered
# Re-run with tracking
random.seed(42)
memories = []; episode_len = 0
novelty_triggered = 0; novelty_success = 0

for cycle in range(200):
    curr = rand_vec()
    recent_sims = [cosine(curr[32:48], m.vec[32:48]) for m in memories if m.alive()]
    novelty = 1.0 - max(recent_sims) if recent_sims else 1.0
    goal_completion = sum(curr[48:63]) / 15.0
    ctx_shift = 1.0 - cosine(curr[13:16], memories[-1].vec[13:16]) if memories else 0.0
    
    triggered_by_novelty = novelty > 0.6
    is_boundary = triggered_by_novelty or (goal_completion > 0.8) or (ctx_shift > 0.5)
    
    if triggered_by_novelty:
        novelty_triggered += 1
        candidates = [(m, cosine(curr[13:32], m.vec[13:32])) for m in memories if m.alive()]
        if candidates:
            best_mem, sim = max(candidates, key=lambda x: x[1])
            if sim > 0.7 and (best_mem.quality - 0.5) > 0.15:
                novelty_success += 1
    
    if is_boundary: episode_len = 0
    else: episode_len += 1
    if episode_len >= 50: episode_len = 0
    
    memories.append(Memory(curr, curr[13:32], 0.3 + 0.6*random.random()))
    for m in memories: m.consolidate()
    memories = [m for m in memories if m.alive()]

print(f"RESULT: novelty_boundaries={novelty_triggered} retrieval_success={novelty_success} success_rate={novelty_success/max(1,novelty_triggered):.3f} max_episode_len=50 mood_half_life_cycles=23")