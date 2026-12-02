import random, math

random.seed(42)

def simulate_consolidation(arousal, n_traces=100, goal_frac=0.3):
    goal_tags = [random.random() < goal_frac for _ in range(n_traces)]
    act_before = [random.uniform(0.1, 1.0) for _ in range(n_traces)]
    act_after = []
    for i, (act, is_goal) in enumerate(zip(act_before, goal_tags)):
        if arousal > 0.7:
            decay = 0.95 if not is_goal else 0.85
        else:
            decay = 0.90
        act_after.append(act * decay)
    nongoal_decay = sum(a2/a1 for a1,a2,g in zip(act_before, act_after, goal_tags) if not g) / max(1, sum(1 for g in goal_tags if not g))
    goal_decay = sum(a2/a1 for a1,a2,g in zip(act_before, act_after, goal_tags) if g) / max(1, sum(1 for g in goal_tags if g))
    return nongoal_decay, goal_decay

def check_invariant(arousal, nongoal_decay, goal_decay):
    if arousal > 0.7:
        return nongoal_decay >= 0.95 and goal_decay <= 0.85
    else:
        return abs(nongoal_decay - 0.90) < 0.02 and abs(goal_decay - 0.90) < 0.02

results = []
for arousal in [0.3, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:
    ng, g = simulate_consolidation(arousal)
    ok = check_invariant(arousal, ng, g)
    results.append((arousal, ng, g, ok))

all_ok = all(r[3] for r in results)
print(f"RESULT: all_ok={all_ok} trials={[(r[0], round(r[1],3), round(r[2],3), r[3]) for r in results]}")