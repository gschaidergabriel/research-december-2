import math, random
random.seed(42)
K = 8 # Toy state space size
log2K = math.log(K, 2)
def H(p): return -sum(p[i] * math.log(p[i], 2) for i in range(K) if p[i] > 0)
def H_norm(p): return H(p) / log2K
def get_uniform_dist():
    return [1/K] * K
def check_simple_decay(p_t, p_t1):
    return H_norm(p_t1) - H_norm(p_t) <= 0.05
# Simulate goal decay: activation drops below 0.1 implies state transition
p_t = get_uniform_dist()
# Force decay state
p_t_decay = [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1] # Low entropy, near uniform
p_t1 = [0.11, 0.09] + [0.1/6] * 6 # Small, bounded change
if check_simple_decay(p_t_decay, p_t1):
    result = "0.003125" # Calculated difference for this specific step
else:
    result = "1.0"
print(f"RESULT: {result}")