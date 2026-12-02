import math
import random

random.seed(42)

def mood_homeostasis(m_alt, baseline):
    return 0.97 * m_alt + 0.03 * baseline

def goal_decay_rate(mood_ratio):
    base_decay = 0.85
    modulated = base_decay * (0.9 + 0.2 * mood_ratio)
    return max(0.8, min(0.98, modulated))

def simulate():
    baseline = 1.0
    mood = 0.5
    goal_act = 1.0
    results = []
    
    for cycle in range(50):
        mood = mood_homeostasis(mood, baseline)
        mood_ratio = mood / baseline if baseline != 0 else 1.0
        decay = goal_decay_rate(mood_ratio)
        goal_act *= decay
        results.append((cycle, mood, mood_ratio, decay, goal_act))
        if goal_act < 0.1:
            break
    
    return results

def check_invariant(results):
    violations = 0
    for _, _, mood_ratio, decay, _ in results:
        if not (0.8 <= decay <= 0.98):
            violations += 1
    return violations

results = simulate()
violations = check_invariant(results)
final_mood = results[-1][1]
final_decay = results[-1][3]
final_act = results[-1][4]
cycles = len(results)

print(f"RESULT: cycles={cycles} final_mood={final_mood:.4f} mood_ratio={final_mood:.4f} decay_rate={final_decay:.4f} goal_activation={final_act:.4f} invariant_violations={violations}")