import math, random
random.seed(42)
def softmax(v):
    e = [math.exp(x) for x in v]
    s = sum(e)
    return [x/s for x in e]
def calculate_entropy(p):
    if sum(p) == 0: return 0.0
    return -sum(pi * math.log(pi, 2) for pi in p) / math.log(16, 2)
def check_coupling(cycles):
    mood_reset_cycles = 5
    cycles_since_reset = min(cycles, mood_reset_cycles)
    decay_threshold = 1.0 - 0.97 ** cycles_since_reset
    # Toy state: low entropy (focused) and low risk (safe policy)
    attention_vec = [0.1]*16 + [0.9]*16 # High concentration on one bin
    mood_state = {"reset_cycle": mood_reset_cycles}
    tau = 0.1
    policy = "safe"
    attention_probs = softmax(attention_vec[16:32])
    attention_entropy = calculate_entropy(attention_probs)
    # Toy risk: low risk when focused
    risk = 0.05 if attention_entropy <= decay_threshold else 0.5
    return (attention_entropy <= decay_threshold) and (risk <= tau)
cycles = 10
result = check_coupling(cycles)
print(f"RESULT: {result} for {cycles} cycles")