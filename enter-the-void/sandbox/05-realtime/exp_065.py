import random, math

random.seed(42)

# Framework constants from daemon equations
MOOD_DECAY = 0.97
MOOD_BASELINE_WEIGHT = 0.03
GOAL_DECAY = 0.85
BASELINE = 0.0

def F_affect(mood_t, event_valence):
    """Affective update per daemon eq: m_neu = 0.97*m_alt + 0.03*baseline + event"""
    return MOOD_DECAY * mood_t + MOOD_BASELINE_WEIGHT * BASELINE + event_valence

def decay_goal_activation(activation):
    """Goal decay per daemon eq: activation *= 0.85"""
    return activation * GOAL_DECAY

def simulate(goal_activation_start, event_sequence):
    """Run both systems in parallel, return affect trajectory"""
    mood = 0.0
    activation = goal_activation_start
    mood_trace = []
    for ev in event_sequence:
        mood = F_affect(mood, ev)
        activation = decay_goal_activation(activation)
        mood_trace.append(mood)
    return mood_trace, activation

# Test: identical events, different goal activations must yield identical affect traces
events = [random.uniform(-1, 1) for _ in range(20)]

trace_low, _ = simulate(0.1, events)
trace_high, _ = simulate(100.0, events)
trace_mid, _ = simulate(1.0, events)

# Verify independence: max difference should be 0 (within float precision)
max_diff = max(abs(a - b) for a, b in zip(trace_low, trace_high))
max_diff2 = max(abs(a - b) for a, b in zip(trace_low, trace_mid))

# Verify mood homeostasis convergence rate (halving ~23 cycles at 0.97)
mood = 1.0
for _ in range(23):
    mood = F_affect(mood, 0.0)
halving_ratio = mood / 0.5  # should approach 1.0

print(f"RESULT: max_diff_low_vs_high={max_diff:.2e} max_diff_low_vs_mid={max_diff2:.2e} halving_ratio_after_23={halving_ratio:.4f}")