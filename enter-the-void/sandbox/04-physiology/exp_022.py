// Testing the invariance I_RiskProportionalDecay with a deterministic loop
import random
random.seed(42)
def calculate_decay_factor(current_risk, tau):
    return min(0.85, 1 - 0.1 * (current_risk - tau))

activation = 1.0
tau = 5.0
k = 0.1
iterations = 5

for i in range(iterations):
    # Simulate risk: high risk when i >= 2
    current_risk = 8.0 if i >= 2 else 3.0
    expected_factor = 1 - k * (current_risk - tau)
    actual_factor = calculate_decay_factor(current_risk, tau)
    
    # Check invariance I_RiskProportionalDecay
    assert activation <= activation * min(0.85, expected_factor)
    
    activation *= actual_factor

print(f"RESULT: final_activation={activation:.4f}")