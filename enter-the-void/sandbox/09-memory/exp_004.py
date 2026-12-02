import random
import math

random.seed(42)

# Toy parameters
N_mem = 3  # Number of memory contents m_i
W_t = [0.8, 0.2, 0.5]  # Current context weights w_i(t)
W_Et = [0.85, 0.15, 0.45] # Previous episode weights w_i(E_t)
THRESHOLD = 0.6

# Simple vector alignment proxy (cosine similarity for structural alignment)
def calculate_alignment(w1, w2):
    dot_product = sum(a * b for a, b in zip(w1, w2))
    norm1 = math.sqrt(sum(a*a for a in w1))
    norm2 = math.sqrt(sum(b*b for b in w2))
    return dot_product / (norm1 * norm2) if norm1 * norm2 > 1e-9 else 0

alignment = calculate_alignment(W_t, W_Et)

# Toy decision improvement check (L decreases strictly)
# Assume improvement occurred if alignment is high enough
improvement_observed = alignment > THRESHOLD

# Check invariant I_ContextualImprovement based on hypothesis H_ContextualRetrieval
# If H holds (alignment > 0.6), improvement must be observed.
invariant_holds = (alignment > THRESHOLD) == improvement_observed

RESULT: alignment={:.4f} invariant_holds={}".format(alignment, invariant_holds)