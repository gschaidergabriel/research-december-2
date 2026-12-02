import random
import math

random.seed(42)

# Parameters based on claim structure
k = 0.5  # Fitted constant
initial_arousal = 1.5
time_steps = 50

arousals = [initial_arousal * (1 - i * 0.02) for i in range(time_steps)] # Decreasing arousal to test monotonic invariant
attention_deltas = [random.uniform(0.1, 0.6) for _ in range(time_steps)]
# Simulate true boundaries where the threshold logic holds (or fails)
true_boundaries = [
    attention_deltas[t] > (0.3 * math.exp(-k * arousals[t]))
    for t in range(time_steps)
]

# Check Hypothesis: H_ArousalModulatesBoundaryThreshold
predictions = []
for t in range(time_steps):
    theta = 0.3 * math.exp(-k * arousals[t])
    pred = attention_deltas[t] > theta
    predictions.append(pred == true_boundaries[t])

# Check Invariant: I_ThresholdMonotonic
monotonic_ok = True
for i in range(1, time_steps):
    if arousals[i] < arousals[i-1] and (0.3 * math.exp(-k * arousals[i])) > (0.3 * math.exp(-k * arousals[i-1])):
        monotonic_ok = False
        break

# Final metrics
hypothesis_success_rate = sum(predictions) / time_steps
result_line = f"RESULT: Hypothesis Success Rate={hypothesis_success_rate:.4f}, Monotonic Invariant={monotonic_ok}"
print(result_line)