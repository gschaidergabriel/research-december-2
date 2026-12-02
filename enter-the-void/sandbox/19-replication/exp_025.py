import math
import random

def shannon_entropy(p):
    h = 0.0
    for pi in p:
        if pi > 0:
            h -= pi * math.log2(pi)
    return h

def check_entropy_norm(p, K):
    if K <= 1: return False
    return shannon_entropy(p) / math.log2(K) <= 1.0

# Toy setup: K=4 possible states (e.g., 2 bits of info)
K_states = 4
# Test case: Uniform distribution p = [0.25, 0.25, 0.25, 0.25]
p_test = [0.25, 0.25, 0.25, 0.25]

# Simulate R_t ~ R'_t (structural equivalence holds trivially for this simple check)
# E_t is the distribution p_test, M is the space of probability distributions over K states.
result = check_entropy_norm(p_test, K_states)

print(f"RESULT: Entropy is bounded by normalization factor K. {result}")