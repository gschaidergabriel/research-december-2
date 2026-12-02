import math
import random
import sys

# Seed for determinism
random.seed(42)

# Experience vector: 64 dims
# dims 16-31: attention (16 dims)
# dims 32-47: recent experience (16 dims)
# dims 48-63: goals (16 dims)
# dims 0-15: hardware+mood+time (16 dims)

def l2_norm(vec):
    return math.sqrt(sum(x*x for x in vec))

def cos_sim(a, b):
    dot = sum(ai*bi for ai, bi in zip(a, b))
    na = l2_norm(a)
    nb = l2_norm(b)
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)

def generate_experience_stream(n_steps=200, n_contexts=4):
    """Generate synthetic experience stream with attention shifts at context boundaries."""
    stream = []
    # Create distinct attention patterns for each context
    context_attention = []
    for _ in range(n_contexts):
        base = [random.gauss(0, 1) for _ in range(16)]
        norm = l2_norm(base)
        context_attention.append([x/norm for x in base])
    
    # Semantic memory contents (16 dims each)
    semantic_memory = []
    for _ in range(n_contexts * 3):
        m = [random.gauss(0, 1) for _ in range(16)]
        norm = l2_norm(m)
        semantic_memory.append([x/norm for x in m])
    
    steps_per_context = n_steps // n_contexts
    current_context = 0
    
    for t in range(n_steps):
        if t > 0 and t % steps_per_context == 0:
            current_context = min(current_context + 1, n_contexts - 1)
        
        # Attention vector with noise
        attn = [context_attention[current_context][i] + random.gauss(0, 0.05) for i in range(16)]
        norm = l2_norm(attn)
        attn = [x/norm for x in attn]
        
        # Recent experience correlates with attention
        recent = [attn[i] + random.gauss(0, 0.1) for i in range(16)]
        norm = l2_norm(recent)
        recent = [x/norm for x in recent]
        
        # Goals
        goals = [random.gauss(0, 0.5) for _ in range(16)]
        norm = l2_norm(goals)
        goals = [x/norm for x in goals]
        
        # Hardware/mood/time (first 16 dims)
        hw = [random.gauss(0, 0.3) for _ in range(16)]
        
        exp_vec = hw + attn + recent + goals
        stream.append({
            't': t,
            'vector': exp_vec,
            'attention': attn,
            'context': current_context,
            'semantic_memories': semantic_memory
        })
    return stream


def segment_episodes_attention(stream, threshold=0.3):
    """Segment episodes by attention shift (ΔA > threshold)."""
    boundaries = [0]
    for t in range(1, len(stream)):
        delta_vec = [stream[t]['attention'][i] - stream[t-1]['attention'][i] for i in range(16)]
        delta = l2_norm(delta_vec)
        if delta > threshold:
            boundaries.append(t)
    boundaries.append(len(stream))
    
    episodes = []
    for i in range(len(boundaries)-1):
        episodes.append({
            'start': boundaries[i],
            'end': boundaries[i+1],
            'indices': list(range(boundaries[i], boundaries[i+1]))
        })
    return episodes


def segment_episodes_timewindow(stream, window_size=50):
    """Segment episodes by fixed time windows."""
    episodes = []
    for start in range(0, len(stream), window_size):
        end = min(start + window_size, len(stream))
        episodes.append({
            'start': start,
            'end': end,
            'indices': list(range(start, end))
        })
    return episodes


def compute_hyperposition(episode, stream):
    """Compute z(t) = Σ w_i(t) m_i for episode.
    Weights w_i based on attention similarity to semantic memories."""
    if not episode['indices']:
        return [0.0]*16
    
    # Average attention in episode
    avg_attn = [0.0]*16
    for idx in episode['indices']:
        for i in range(16):
            avg_attn[i] += stream[idx]['attention'][i]
    n = len(episode['indices'])
    avg_attn = [x/n for x in avg_attn]
    
    # Weights: cosine similarity to each semantic memory
    memories = stream[0]['semantic_memories']
    weights = []
    for m in memories:
        w = cos_sim(avg_attn, m)
        weights.append(max(0, w))  # ReLU
    
    # Normalize weights
    w_sum = sum(weights)
    if w_sum > 0:
        weights = [w/w_sum for w in weights]
    else:
        weights = [1.0/len(weights)] * len(weights)
    
    # z = Σ w_i m_i
    z = [0.0]*16
    for w, m in zip(weights, memories):
        for i in range(16):
            z[i] += w * m[i]
    return z


def retrieval_precision(episodes, stream, query_context):
    """Simulate retrieval: find episode whose z best matches query context.
    Return precision = 1 if correct episode retrieved, else 0."""
    # Query vector based on query_context's semantic memory
    memories = stream[0]['semantic_memories']
    query_vec = memories[query_context * 3]  # First memory of that context
    
    best_sim = -1
    best_ep_idx = -1
    for ep_idx, ep in enumerate(episodes):
        z = compute_hyperposition(ep, stream)
        sim = cos_sim(z, query_vec)
        if sim > best_sim:
            best_sim = sim
            best_ep_idx = ep_idx
    
    # Check if best episode belongs to query_context
    if best_ep_idx >= 0 and best_ep_idx < len(episodes):
        ep_context = stream[episodes[best_ep_idx]['indices'][0]]['context']
        return 1.0 if ep_context == query_context else 0.0
    return 0.0


def check_context_binding(ep_start, ep_end, stream, query_ctx):
    """Invariant I_ContextBinding: cos_sim(z(ep_end), query_ctx) > cos_sim(z(ep_start), query_ctx) + 0.1"""
    z_start = compute_hyperposition(ep_start, stream)
    z_end = compute_hyperposition(ep_end, stream)
    memories = stream[0]['semantic_memories']
    query_vec = memories[query_ctx * 3]
    
    sim_start = cos_sim(z_start, query_vec)
    sim_end = cos_sim(z_end, query_vec)
    return sim_end > sim_start + 0.1


def run_simulation():
    print("Generating experience stream...")
    stream = generate_experience_stream(n_steps=200, n_contexts=4)
    
    print("Segmenting by attention shifts...")
    attn_episodes = segment_episodes_attention(stream, threshold=0.3)
    
    print("Segmenting by fixed time windows...")
    time_episodes = segment_episodes_timewindow(stream, window_size=50)
    
    print(f"Attention episodes: {len(attn_episodes)}")
    print(f"Time-window episodes: {len(time_episodes)}")
    
    # Test retrieval precision for each context
    n_contexts = 4
    attn_precisions = []
    time_precisions = []
    
    for ctx in range(n_contexts):
        # Run multiple queries per context
        n_queries = 10
        attn_hits = 0
        time_hits = 0
        for _ in range(n_queries):
            attn_hits += retrieval_precision(attn_episodes, stream, ctx)
            time_hits += retrieval_precision(time_episodes, stream, ctx)
        attn_prec = attn_hits / n_queries
        time_prec = time_hits / n_queries
        attn_precisions.append(attn_prec)
        time_precisions.append(time_prec)
        print(f"Context {ctx}: attn_prec={attn_prec:.3f}, time_prec={time_prec:.3f}, diff={attn_prec-time_prec:.3f}")
    
    avg_attn = sum(attn_precisions) / n_contexts
    avg_time = sum(time_precisions) / n_contexts
    improvement = avg_attn - avg_time
    
    print(f"\nAverage attention precision: {avg_attn:.3f}")
    print(f"Average time-window precision: {avg_time:.3f}")
    print(f"Improvement: {improvement:.3f}")
    
    # Test invariant I_ContextBinding
    print("\nTesting invariant I_ContextBinding...")
    binding_passed = 0
    binding_total = 0
    for ctx in range(n_contexts):
        # Find episodes for this context
        ctx_attn_eps = [ep for ep in attn_episodes if stream[ep['indices'][0]]['context'] == ctx]
        if len(ctx_attn_eps) >= 2:
            for i in range(len(ctx_attn_eps)-1):
                binding_total += 1
                if check_context_binding(ctx_attn_eps[i], ctx_attn_eps[i+1], stream, ctx):
                    binding_passed += 1
    
    binding_rate = binding_passed / binding_total if binding_total > 0 else 0
    print(f"Context binding rate: {binding_rate:.3f} ({binding_passed}/{binding_total})")
    
    # Assertions for the hypothesis
    # H_Episode_AttentionBound: improvement >= 0.15
    assert improvement >= 0.15, f"H_Episode_AttentionBound FAILED: improvement {improvement:.3f} < 0.15"
    
    # I_ContextBinding: binding rate should be high
    assert binding_rate >= 0.5, f"I_ContextBinding FAILED: binding rate {binding_rate:.3f} < 0.5"
    
    print("\n=== ALL ASSERTIONS PASSED ===")
    print("EXPECT_MARKER: EPISODE_BOUNDARY_SIMULATION_SUCCESS")
    return True

if __name__ == "__main__":
    try:
        run_simulation()
    except AssertionError as e:
        print(f"ASSERTION FAILED: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
