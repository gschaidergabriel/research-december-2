import math
import random

def check_risk_decay(initial_activation, risk_high, tau_threshold, k_mod):
    # Simulate the hypothesized risk modulation
    rho_alpha = risk_high if risk_high else tau_threshold - 1
    
    decay_factor = 0.85
    if rho_alpha > tau_threshold:
        # Apply the hypothesized modulation: min(0.85, 1 - k * (rho_alpha - tau))
        modulated = min(0.85, 1.0 - k_mod * (rho_alpha - tau_threshold))
        decay_factor = modulated
        
    new_activation = initial_activation * decay_factor
    return decay_factor, new_activation

# Fixed seed for determinism
random.seed(42)

# Parameters based on claim and framework (toy values)
initial_act = 1.0
tau = 10.0
k_mod = 0.1

# Test Case 1: Risk low (should use standard decay)
decay1, act1 = check_risk_decay(initial_act, False, tau, k_mod)

# Test Case 2: Risk high (should use modulated decay < 0.85)
risk_high_val = 15.0 # rho_alpha > tau
decay2, act2 = check_risk_decay(initial_act, True, tau, k_mod)

# Assertion check based on hypothesis: if risk > tau, decay < 0.85
assert decay2 < 0.85, "Modulation failed: decay rate did not decrease below 0.85"

# Final numerical result
print(f"RESULT: Decay rates observed: {decay1:.4f} vs {decay2:.4f}")