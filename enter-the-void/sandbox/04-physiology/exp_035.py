# Tests whether goal decay below 0.1 guarantees risk-bound satisfaction.
import math
import random

random.seed(42)

def goal_decay(activation, steps=1):
    for _ in range(steps):
        activation *= 0.85
    return activation

def risk_measure(energy_reserve, sensor_reliability, goal_activation, harm_scale=1.0):
    c = max(0.0, 1.0 - sensor_reliability)
    h = harm_scale * (1.0 - energy_reserve) * (1.0 + 0.5 * goal_activation)
    return c * h

def check_risk_bound(risk_val, tau=0.15):
    return risk_val <= tau

def simulate():
    tau = 0.15
    results = []
    
    for _ in range(1000):
        energy = random.uniform(0.2, 1.0)
        reliability = random.uniform(0.3, 1.0)
        goal_act = random.uniform(0.05, 1.0)
        
        steps_to_decay = 0
        while goal_act >= 0.1 and steps_to_decay < 50:
            goal_act = goal_decay(goal_act, 1)
            steps_to_decay += 1
        
        risk = risk_measure(energy, reliability, goal_act)
        safe = check_risk_bound(risk, tau)
        results.append((goal_act < 0.1, safe, risk))
    
    decayed_unsafe = sum(1 for d, s, r in results if d and not s)
    decayed_total = sum(1 for d, s, r in results if d)
    
    return decayed_unsafe, decayed_total, results

decayed_unsafe, decayed_total, _ = simulate()

assert decayed_total > 0, "No decayed goals in simulation"
assert decayed_unsafe > 0, "Goal decay should not guarantee safety"

RESULT: decayed_unsafe={decayed_unsafe} decayed_total={decayed_total} risk_violations_with_decayed_goals={decayed_unsafe/decayed_total:.3f}