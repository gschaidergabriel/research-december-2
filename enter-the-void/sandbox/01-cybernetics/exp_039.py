// comment line (free prose lives here)
import math
import random
random.seed(42)

def check_stability(risk, tau, k, decay_target=0.85):
    # Corresponds to I_StableCompensate: (risk <= tau) ==> (1 - k * risk >= decay_target)
    if risk <= tau:
        return (1.0 - k * risk) >= decay_target
    return True # Implication holds vacuously if premise is false

# Test 1: Stable compensation (Risk below threshold)
risk1, tau1, k1 = 0.1, 0.5, 0.5 # 1 - 0.5*0.1 = 0.95 >= 0.85
stable1 = check_stability(risk1, tau1, k1)

# Test 2: Boundary compensation (Risk at threshold)
risk2, tau2, k2 = 0.5, 0.5, 0.5 # 1 - 0.5*0.5 = 0.75 < 0.85 (Fails H_StableCompensate)
stable2 = check_stability(risk2, tau2, k2)

# Test 3: Oscillation (Risk above threshold, should pass vacuously)
risk3, tau3, k3 = 0.6, 0.5, 0.5
stable3 = check_stability(risk3, tau3, k3)

# Check for required condition adherence (H_StableCompensate must hold for Test 1, fail for Test 2)
assert stable1 == True
assert stable2 == False
assert stable3 == True

# Measurement for final line (using stable1 result as positive verification)
final_decay_check = 1.0 - k1 * risk1

RESULT: H_StableCompensate holds when decay is {final_decay_check:.3f}