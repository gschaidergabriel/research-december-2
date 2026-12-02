import random, math

random.seed(42)

def entropy(probs):
    return -sum(p * math.log2(p) for p in probs if p > 0)

def normalize(v):
    s = sum(v)
    return [x / s for x in v] if s > 0 else [1.0 / len(v)] * len(v)

class ToyRNN:
    def __init__(self, state_dim=8, obs_dim=4):
        self.state_dim = state_dim
        self.obs_dim = obs_dim
        self.W_rec = [[random.uniform(-0.5, 0.5) for _ in range(state_dim)] for _ in range(state_dim)]
        self.W_out = [[random.uniform(-0.5, 0.5) for _ in range(state_dim)] for _ in range(obs_dim)]
        self.W_fb = [[random.uniform(-0.3, 0.3) for _ in range(state_dim)] for _ in range(state_dim)]
        self.context_weights = [1.0] * state_dim
        self.history = []

    def step(self, inp=None):
        prev = self.history[-1] if self.history else [0.0] * self.state_dim
        nxt = [0.0] * self.state_dim
        for i in range(self.state_dim):
            acc = sum(self.W_rec[i][j] * prev[j] * self.context_weights[j] for j in range(self.state_dim))
            if inp and i < len(inp):
                acc += inp[i]
            nxt[i] = math.tanh(acc)
        self.history.append(nxt)
        obs = [0.0] * self.obs_dim
        for i in range(self.obs_dim):
            obs[i] = math.tanh(sum(self.W_out[i][j] * nxt[j] for j in range(self.state_dim)))
        return obs, nxt

    def apply_feedback(self, k, strength=0.5):
        if len(self.history) <= k:
            return
        target = self.history[-k-1]
        current = self.history[-1]
        for i in range(self.state_dim):
            fb = sum(self.W_fb[i][j] * (target[j] - current[j]) for j in range(self.state_dim))
            self.context_weights[i] = max(0.1, min(2.0, self.context_weights[i] + strength * fb))

def ambiguous_percept():
    return normalize([random.uniform(0.2, 0.8) for _ in range(4)])

def run_trial():
    rnn = ToyRNN()
    for _ in range(5):
        rnn.step(ambiguous_percept())
    obs_before = [rnn.step()[0] for _ in range(20)]
    H_before = entropy(normalize([sum(col) for col in zip(*obs_before)]))
    rnn.apply_feedback(k=3, strength=0.8)
    for _ in range(3):
        rnn.step()
    obs_after = [rnn.step()[0] for _ in range(20)]
    H_after = entropy(normalize([sum(col) for col in zip(*obs_after)]))
    return H_before - H_after

deltas = [run_trial() for _ in range(50)]
mean_delta = sum(deltas) / len(deltas)
success = sum(1 for d in deltas if d > 0.1) / len(deltas)
print(f"RESULT: mean_H_reduction={mean_delta:.4f}, P(>0.1)={success:.2f}, threshold=0.1")