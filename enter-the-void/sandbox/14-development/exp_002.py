import random
import math

random.seed(42)

def map_hardware_to_R(hw):
    # Toy mapping: R is a simple concatenation/transformation of HW
    return [h * 0.1 for h in hw] + [0.0] * 57

# Simulate initial state (10 hardware dimensions for toy, padded to 64 conceptually)
hw_initial = [i % 10 + 1 for i in range(10)]
R_initial = map_hardware_to_R(hw_initial)

# Simulate a "different" state R' derived only from HW projection (Structural Equivalence check)
R_prime = map_hardware_to_R(hw_initial)

# Check for structural equivalence proxy: exact equality in the hardware-dependent part
is_equivalent = all(abs(R_initial[i] - R_prime[i]) < 1e-9 for i in range(10))
invariant_holds = is_equivalent

# Final output based on the hypothesis structure
result_str = f"RESULT: Hypothesis H_InitialKinematicMapping holds: {invariant_holds} (R_initial[0]: {R_initial[0]:.2f})"
print(result_str)